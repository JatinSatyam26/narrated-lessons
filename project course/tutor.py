"""The teaching assistant behind the Ask and Interview buttons. Started by "Start with tutor.cmd". Standard library only.
It shows the lessons on this computer only (127.0.0.1) and answers questions with the Claude Code program (claude),
using your own Claude sign-in. Claude gets no tools. It sees only the text this program sends: the lessons and the fitting copies from sources/.
"""
import collections, contextlib, http.server, json, math, os, pathlib, queue, re, secrets, shutil, subprocess, sys, threading, time, urllib.request, webbrowser, zlib
HERE = pathlib.Path(__file__).resolve().parent
C = json.loads((HERE / 'course.json').read_text(encoding='utf-8')); L = C['L']
PAGE, SRC, SAVED, TALKS = HERE.parent / C['page'], HERE / 'sources', HERE / 'questions.json', HERE / 'interviews.json'
PORT = 8700 + zlib.crc32(C['key'].encode()) % 200; URL = f'http://127.0.0.1:{PORT}/'; TOKEN = secrets.token_urlsafe(24)
LOCK = threading.Lock(); NEED = dict(flow='boxes', stack='layers', cards='cards', compare='left right', analogy='rows', timeline='events', bars='bars', formula='formula', number='number',
                                     code='code', funnel='inn middle out', loop='steps', branch='q yes no', quote='text', ribbon='parts')
words = lambda s: re.findall(r'[a-z0-9]{3,}', re.sub(r'([a-z])([A-Z])|_', r'\1 \2', s).lower())


def saved(f=SAVED):
    try: return json.loads(f.read_text(encoding='utf-8'))
    except (OSError, ValueError): return []


def store(f, change):
    with LOCK: f.write_text(json.dumps(change(saved(f)), ensure_ascii=False, indent=1), encoding='utf-8')


def spoken(t):
    for a, b in C['say'].items(): t = re.sub(r'(?<!\w)' + re.escape(a) + r'(?!\w)', lambda m: b, t)
    return t


# ---- the sources, cut into pieces, so that the likely ones go along with the question and save reading time
FILES = {p.relative_to(SRC).as_posix(): p.read_text(encoding='utf-8', errors='replace') for p in sorted(SRC.rglob('*')) if p.is_file()} if SRC.exists() else {}


def cut(t, size=2600):
    """(first line number, text) pieces of about the same length"""
    o, n, c = [], 1, []
    for i, x in enumerate(t.split('\n'), 1):
        c.append(x[:1500])
        if sum(map(len, c)) > size: o.append((n, '\n'.join(c))); n, c = i + 1, []
    return o + [(n, '\n'.join(c))] if c else o


stem = lambda w: re.sub(r'(ings?|ed|es|s|e)$', '', w) if len(w) > 4 else w
PIECES = [(f, n, t) for f, x in FILES.items() for n, t in cut(x)]
BAG = [collections.Counter(map(stem, words(f + ' ' + t))) for f, _, t in PIECES]; DF = collections.Counter(w for b in BAG for w in b); AVG = sum(sum(b.values()) for b in BAG) / max(1, len(BAG))


def rank(q, context):
    """The pieces of the sources that share the rarest words with the question (BM25), best first"""
    want = collections.Counter({stem(w): 1 for w in words(context)}); want.update({stem(w): 2 for w in words(q)})
    score = lambda b: sum(n * math.log(1 + (len(BAG) - DF[w] + .5) / (DF[w] + .5)) * b[w] * 2.2 / (b[w] + 1.2 * (.25 + .75 * sum(b.values()) / AVG)) for w, n in want.items() if w in b)
    return [i for s, i in sorted(((score(b), i) for i, b in enumerate(BAG)), reverse=True) if s > 0]


def material(order, chosen):
    """The chosen files in full (a very long one: its best pieces), then a few good pieces from other files"""
    out, left = '', 80000
    for f in chosen:
        t = FILES[f]
        if len(t) > min(left, 45000): t = '\n[...]\n'.join(PIECES[i][2] for i in sorted([i for i in order if PIECES[i][0] == f][:max(1, min(left, 30000) // 2700)]))
        out += f'\n### {f}\n{t}\n'; left -= len(t)
    more = [i for i in order if PIECES[i][0] not in chosen][:4]
    return out + ''.join(f'\n### {PIECES[i][0]}, a part from line {PIECES[i][1]}\n{PIECES[i][2]}\n' for i in more), set(chosen) | {PIECES[i][0] for i in more}


def course():
    o = f"\n\n# The course: {C['title']}\n"
    for n, l in enumerate(L, 1):
        o += f"\n## {C['unit']} {n}: {l['t']} ({l['big']})\n" + '\n'.join(f"{n}.{k} {t}" for k, (t, v) in enumerate(l['b'])) + f"\nMain sentence: {l['own']}\n"
    return o


def index():
    head = lambda t: ' '.join(re.sub(r'[#"*\'/]+', ' ', ' '.join(x for x in t.split('\n')[:12] if 'Copyright' not in x and 'SPDX' not in x)).split())[:160]
    return '\n'.join(f'- {f} ({t.count(chr(10)) + 1} lines): {head(t)}' for f, t in FILES.items())


PICK = """You choose which source files a teacher must read to answer a learner's question exactly. Slides, reports and READMEs only summarise.
For how, why, when, which or what-if, choose the program, query, data or original document that really decides the answer. Choose a report only when the question is about results, reasons or text.
Reply with a JSON list of 1 to 3 file names from the list, the most important first, and nothing else. Reply [] if no file can help (general knowledge)."""


def prompt(a, ex):
    l, b = a['l'], a['b']; x = L[l]; o = f"The learner is at {C['unit']} {l + 1} ({x['t']}), beat {l + 1}.{b}.\nThey just heard: {x['b'][b][0]}\n"
    if a.get('parent'): o += f"\nThis is a follow-up inside your earlier answer:\n{a['parent']}\n"
    return o + f"\n<files>{ex}</files>\n\nTheir question: {a['q']}\n\nAnswer now with the JSON lines."


def beat(o, last):
    """One line from Claude -> (text, text for the voice, picture). A drawing that is not usable becomes a sentence card."""
    t = str(o.get('say', '')).strip()
    if not t: return None
    v = None; m = re.fullmatch(r'(\d+)\.(\d+)', str(o.get('show', '')))
    if m and 0 < int(m[1]) <= len(L) and int(m[2]) < len(L[int(m[1]) - 1]['b']): v = L[int(m[1]) - 1]['b'][int(m[2])][1]
    d, p = o.get('d'), o.get('p')
    if not v and d in NEED:
        if not p and last.get('d') == d: p = last['p']
        if isinstance(p, dict) and all(p.get(k) for k in NEED[d].split()):
            k = int(o['k']) if str(o.get('k')).isdigit() else 0; x = p.get('focus' if d == 'code' else 'lines' if d == 'formula' else NEED[d].split()[0]); n = len(x) if isinstance(x, list) and d != 'compare' else dict(compare=2, branch=2, number=1).get(d, 0)
            v = dict(d=d, k=k if k <= n else 0, p=p)                       # a step that does not exist would highlight nothing
    return [t, v or dict(d='quote', k=0, p=dict(text=re.split(r'(?<=[.!?]) ', t)[0]))]


def run(system, text, effort):
    """Start Claude once, without any tools. Gives its messages one by one, and None once a second while nothing comes."""
    exe = shutil.which('claude') or str(pathlib.Path.home() / '.local/bin/claude.exe')
    if not os.path.exists(exe): yield dict(type='result', is_error=True, result='The program "claude" (Claude Code) is not installed on this computer.'); return
    f = HERE / f'system_{secrets.token_hex(3)}.tmp'; f.write_text(system, encoding='utf-8')
    cmd = [exe, '-p', '--model', C.get('tutor_model', 'sonnet'), '--effort', effort, '--output-format', 'stream-json', '--verbose', '--include-partial-messages', '--system-prompt-file', str(f),
           '--tools', '', '--setting-sources', '', '--strict-mcp-config', '--disable-slash-commands', '--no-session-persistence']
    env = {k: v for k, v in os.environ.items() if not re.match('CLAUDE|ANTHROPIC', k)}      # your own sign-in, never an API key that costs money
    p = subprocess.Popen(cmd, cwd=HERE, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8', errors='replace', creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    qu = queue.Queue(); threading.Thread(target=lambda: ([qu.put(x) for x in p.stdout], qu.put(None)), daemon=True).start(); t0, raw, ok = time.time(), '', False
    try:
        try: p.stdin.write(text); p.stdin.close()
        except OSError: pass                                           # it ended at once; its message is read below
        while True:
            try: line = qu.get(timeout=1)
            except queue.Empty:
                if time.time() - t0 > 180: yield dict(type='result', is_error=True, result='No full answer after 3 minutes. Please ask again, maybe in a shorter way.'); return
                yield None; continue
            if line is None: break
            try: o = json.loads(line)
            except ValueError: raw = line.strip() or raw; continue
            ok = ok or o.get('type') == 'result'; yield o
        if not ok: yield dict(type='result', is_error=True, result=raw[:300] or 'Claude stopped without an answer. Please ask again.')
    finally:
        if p.poll() is None: p.kill()
        f.unlink(missing_ok=True)


def talk(system, text, effort, emit):
    """run(), but the waiting seconds go to the page and a failure stops everything"""
    t0 = time.time()
    with contextlib.closing(run(system, text, effort)) as r:
        for o in r:
            if o is None: emit(dict(sec=round(time.time() - t0)))      # also notices when the page was closed or Close was clicked
            elif o.get('type') == 'result' and o.get('is_error'): raise RuntimeError(str(o.get('result')))
            else: yield o


def objects(system, text, emit):
    """The JSON objects in Claude's answer, each one as soon as it is complete"""
    buf, dec = '', json.JSONDecoder()
    for o in talk(system, text, C.get('tutor_effort', 'medium'), emit):
        e = o.get('event') or {}
        if e.get('type') == 'content_block_delta' and e['delta'].get('type') == 'text_delta':
            buf += e['delta']['text']
            while '{' in buf:
                buf = buf[buf.index('{'):]
                try: x, n = dec.raw_decode(buf)
                except ValueError: break
                buf = buf[n:]; yield x


def choose(text, emit):
    """Claude names the files that matter. This program then hands them over in full, so that nothing is answered from memory."""
    if not FILES: return []
    emit(dict(look='your files')); out = []
    for o in talk(PICK, f'{index()}\n\n{text}', 'low', emit):
        m = re.search(r'\[.*?\]', str(o.get('result')), re.S) if o.get('type') == 'result' else None
        if m:
            try: out = known(json.loads(m[0]))
            except ValueError: pass
    if out: emit(dict(look=' and '.join(f.split('/')[-1] for f in out)))
    return out


known = lambda x, n=3: [f for y in (x if isinstance(x, list) else []) for f in FILES if f == y][:n]
texts = lambda x, n=4: [str(y).strip()[:600] for y in (x if isinstance(x, list) else []) if str(y).strip()][:n]


# ---- skill 1: answer a question with a small lesson
def ask(a, emit):
    """Choose the files, then answer. Calls emit(dict) for every part of the answer as soon as it is there."""
    a = dict(q=str(a['q']).strip()[:1500], l=int(a['l']), b=int(a['b']), parent=str(a.get('parent') or '')[:6000]); ctx = L[a['l']]['b'][a['b']][0] + ' ' + a['parent']; assert a['q']
    t0 = time.time(); ans = dict(id=secrets.token_hex(4), q=a['q'], l=a['l'], at=a['b'], t='', big=a['q'], b=[], s=[], own='', terms=[], qa=[], sources=[]); last = {}
    text, seen = material(rank(a['q'], ctx), choose(f"The learner just heard: {ctx[:1500]}\nTheir question: {a['q']}", emit))
    for o in objects((HERE / 'tutor.md').read_text(encoding='utf-8') + course(), prompt(a, text), emit):
        if 'title' in o: ans.update(t=str(o['title'])[:60], big=str(o.get('big') or a['q'])[:140]); emit(dict(head=dict(t=ans['t'], big=ans['big'])))
        elif 'say' in o:
            r = beat(o, last)
            if r: ans['b'].append(r); ans['s'].append(spoken(r[0])); last = r[1] if 'p' in r[1] else {}; emit(dict(beat=r, s=ans['s'][-1], sec=round(time.time() - t0, 1)))
        elif 'own' in o:
            pairs = lambda k: [[str(x[0]), str(x[1])] for x in o.get(k) or [] if isinstance(x, list) and len(x) == 2]
            ans.update(own=str(o['own']), terms=pairs('terms'), qa=pairs('qa'), sources=[f for f in seen if any(str(x).strip() and f.endswith(str(x).strip()) for x in o.get('sources') or [])][:6])
    if not ans['b']: raise RuntimeError('Claude sent no usable answer. Please ask again.')
    ans['t'] = ans['t'] or a['q'][:50]; ans['own'] = ans['own'] or re.split(r'(?<=[.!?]) ', ans['b'][0][0])[0]; ans['sec'] = round(time.time() - t0)
    store(SAVED, lambda d: d + [ans]); emit(dict(done=ans))


# ---- skill 2: the practice interview. The page keeps the interview; each call here is one step of it
WHO = dict(job='a technical interviewer for an engineering job, who asks about choices, details and limits',
           manager='a hiring manager who is not deeply technical and cares about what the learner did, why it mattered, and clear explanations',
           professor='a professor who examines the work, asks how it was proven, and looks for weak points and claims that are too strong',
           examiner='an examiner for this course or certification, who tests understanding and correct use')


OPEN = dict(job='To start, tell me about this work in about one minute. What is it, and what did you do yourself?',
            manager='To start, explain this to me simply. What problem does it solve, and what was your part?',
            professor='To start, please sum up your work in about one minute. What did you do, and what is the main result?',
            examiner='To start, explain in your own words what this is about, and why it matters.')


def part(name):
    """The common rules and one section of interviewer.md, then the course"""
    x = dict(re.findall(r'^# (\w+)\n(.*?)(?=^# |\Z)', (HERE / 'interviewer.md').read_text(encoding='utf-8'), re.M | re.S))
    return x['Always'] + '\n' + x[name] + course()


def setting(a):
    job = str(a.get('job') or '').strip()[:6000]
    return f"You are {WHO.get(a.get('who'), WHO['job'])}.\n" + (f'<job_description>{job}</job_description>\n' if job else '')


def plan(a, emit):
    n, l = max(1, min(10, int(a['n']))), int(a.get('l', -1)); about = f"only about {C['unit']} {l + 1}: {L[l]['t']}" if 0 <= l < len(L) else 'about the whole course'; old = texts(a.get('old'), 60)
    q = f'To start, explain this topic to me in your own words: {L[l]["t"]}.' if 0 <= l < len(L) else OPEN.get(a.get('who'), OPEN['job'])
    emit(dict(item=dict(q=q, s=spoken(q), points=['what it is, in simple words', 'why it matters', 'what they did themselves, if it is their work', 'one concrete fact or result'], files=[], lesson=l + 1 if 0 <= l < len(L) else 1)))
    if n == 1: return
    f = choose(f"This time a practice interview is being prepared, {about}. {setting(a)}Choose the 3 files that hold the main ideas, decisions, results and limits for it. A report is fine here.", emit); emit(dict(base=f[:2]))
    text, _ = material(rank(about + ' '.join(x[0] for x in L[l]['b']) if l >= 0 else C['title'], ''), f); k = 1
    for o in objects(part('Questions'), f"{setting(a)}The interview is {about}. The opening question is done: {q} Write exactly {n - 1} questions that come after it.\n" + ('They had these before:\n- ' + '\n- '.join(old) + '\n' if old else '') + f"\nFile names you can choose from:\n{index()}\n\n<files>{text}</files>\n\nWrite the JSON lines now.", emit):
        if o.get('q') and k < n:
            k += 1; m = str(o.get('lesson')); m = int(m) if m.isdigit() and 0 < int(m) <= len(L) else 0
            emit(dict(item=dict(q=str(o['q'])[:500], s=spoken(str(o['q'])[:500]), points=texts(o.get('points'), 5), files=known(o.get('files'), 2), lesson=m)))
    if k == 1: raise RuntimeError('Claude sent no usable questions. Please try again.')


def judge(a, emit):
    q, ans, files = str(a['q'])[:500], str(a['answer']).strip()[:8000], known(a.get('files'), 2); assert q and ans
    text, _ = material(rank(q + ' ' + ans, ' '.join(texts(a.get('points'), 5))), files or choose(f'A learner must answer this interview question: {q}', emit)); got = {}
    how = f"spoken, {int(a['secs'])} seconds" if a.get('spoken') else 'typed, so ignore the length'; before = str(a.get('before') or '')[:4000]
    msg = f"{setting(a)}" + (f'This is a follow-up. Before it:\n{before}\n' if before else '') + f"\nQuestion: {q}\nexpected: {json.dumps(texts(a.get('points'), 5), ensure_ascii=False)}\n\n<files>{text}</files>\n\nTheir answer ({how}):\n<answer>{ans}</answer>\n\nWrite the two JSON lines now."
    for _ in range(2):                                                 # a reply in a wrong shape happens now and then: ask once more
        for o in objects(part('Feedback'), msg, emit):
            if 'score' in o and 'score' not in got: got.update(score=max(1, min(4, int(o['score']) if str(o['score']).isdigit() else 1)), say=str(o.get('say', ''))[:600]); emit(dict(first=dict(score=got['score'], say=got['say'], s=spoken(got['say']))))
            if 'good' in o or 'better' in o: got.update({k: texts(o.get(k)) for k in ('good', 'wrong', 'missing')}, done=True, better=str(o.get('better') or '')[:1500],      # no better answer: theirs was ready
                                                        follow='' if before else str(o.get('follow') or '')[:500])
        if 'score' in got and 'done' in got: break
    else: raise RuntimeError('Claude sent no usable feedback. Please send the answer again.')
    emit(dict(judged=dict(got, fs=spoken(got['follow']))))


def report(a, emit):
    items = [x for x in a['items'] if isinstance(x, dict) and x.get('answer') and x.get('score')][:30]; assert items; rep = {}
    for o in objects(part('Report'), setting(a) + '\n\n'.join(f"Question {i}{' (follow-up)' if x.get('follow_up') else ''}, lesson {x.get('lesson') or '?'}: {x.get('q')}\nAnswer: {str(x['answer'])[:1500]}\nScore {x['score']} of 4. Wrong: {x.get('wrong')}. Missing: {x.get('missing')}" for i, x in enumerate(items, 1)) + '\n\nWrite the JSON line now.', emit):
        if 'say' in o: rep = dict(say=str(o['say'])[:800], strong=texts(o.get('strong'), 3), work=texts(o.get('work'), 3), lessons=[int(x) for x in o.get('lessons') or [] if str(x).isdigit() and 0 < int(x) <= len(L)][:3])
    if not rep: raise RuntimeError('Claude sent no usable report. Please try again.')
    keep = ('q', 's', 'points', 'files', 'lesson', 'follow_up', 'answer', 'secs', 'spoken', 'score', 'say', 'good', 'wrong', 'missing', 'better', 'done')
    rep = dict(rep, s=spoken(rep['say']), id=secrets.token_hex(4), date=time.strftime('%Y-%m-%d %H:%M'), who=a.get('who') if a.get('who') in WHO else 'job', items=[{k: x.get(k) for k in keep} for x in items])
    store(TALKS, lambda d: d + [rep]); emit(dict(report=rep))


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def out(self, body, kind='application/json', code=200):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header('Content-Type', kind + '; charset=utf-8'); self.send_header('Content-Length', str(len(b))); self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Frame-Options', 'DENY'); self.end_headers(); self.wfile.write(b)

    def ok(self):
        """Only this computer's own page may talk to us, not another web site that is open in the browser."""
        return self.headers.get('Host') == f'127.0.0.1:{PORT}'

    def do_GET(self):
        if not self.ok(): return self.out('{}', code=403)
        if self.path == '/': return self.out(PAGE.read_text(encoding='utf-8').replace('/*TUTOR*/', TOKEN, 1), 'text/html')
        if self.path == '/ping': return self.out(json.dumps(dict(key=C['key'])))
        self.out('{}', code=404)

    def do_POST(self):
        if not self.ok() or not secrets.compare_digest(self.headers.get('X-Tutor', ''), TOKEN): return self.out('{}', code=403)
        try: a = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 200000)) or '{}')
        except ValueError: return self.out('{}', code=400)
        f = dict(talks=TALKS).get(a.get('what'), SAVED)
        if self.path == '/saved': return self.out(json.dumps(saved(f)))
        if self.path == '/forget': store(f, lambda d: [x for x in d if x['id'] != a.get('id')]); return self.out('{}')
        if self.path == '/login':
            subprocess.Popen([shutil.which('claude') or 'claude', 'auth', 'login'], creationflags=getattr(subprocess, 'CREATE_NEW_CONSOLE', 0), env={k: v for k, v in os.environ.items() if not re.match('CLAUDE|ANTHROPIC', k)})
            return self.out('{}')
        do = dict(ask=ask, plan=plan, judge=judge, report=report).get(self.path[1:])
        if not do: return self.out('{}', code=404)
        self.send_response(200); self.send_header('Content-Type', 'application/x-ndjson; charset=utf-8'); self.send_header('Cache-Control', 'no-store'); self.end_headers()

        def emit(o): self.wfile.write((json.dumps(o, ensure_ascii=False) + '\n').encode()); self.wfile.flush()
        print(time.strftime('%H:%M'), self.path[1:], str(a.get('q') or '')[:90], flush=True)
        try:
            try: do(a, emit)
            except RuntimeError as e: print('  problem:', str(e)[:200], flush=True); emit(dict(error=str(e), login=bool(re.search(r'authenticat|log ?in|OAuth', str(e), re.I))))
            except (KeyError, ValueError, TypeError, IndexError, AssertionError) as e: print('  problem:', repr(e), flush=True); emit(dict(error='Something in this request was not right. Please reload the page and try again.'))
        except OSError: print('  stopped', flush=True)


if __name__ == '__main__':
    quiet = '--no-browser' in sys.argv
    try:
        if json.loads(urllib.request.urlopen(URL + 'ping', timeout=2).read()).get('key') == C['key']: print('The tutor is already running.'); quiet or webbrowser.open(URL); sys.exit()
    except OSError: pass
    http.server.ThreadingHTTPServer.allow_reuse_address = os.name != 'nt'      # on Windows this would let two tutors share one port
    s = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), H)
    print(f"{C['title']}\n\nYour lessons with the tutor: {URL}\nKeep this window open while you learn. Close it to stop.\n", flush=True)
    quiet or webbrowser.open(URL)
    try: s.serve_forever()
    except KeyboardInterrupt: pass
