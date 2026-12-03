"""Narrated-lesson kit. Run inside the work folder that holds lessons.py, scenes.js, player.html (and img/).
  python kit.py facts     word counts, minutes, and mistakes in lessons.py (run this first, it is instant)
  python kit.py voice     record the narration on this computer (only new or changed sentences)
  python kit.py build     make the single HTML file named in COURSE['out']
  python kit.py check     draw every picture to check_N.png and list text that overlaps or leaves the canvas
  python kit.py all       facts, voice, build, check
  python kit.py sources   show which files the tutor may read (COURSE['sources']), with secrets removed
  python kit.py ruler NAME         make ruler_NAME.png: img/NAME with a numbered 960 x 540 grid, to read highlight boxes from
  python kit.py pages FILE.pdf     turn PDF pages into img/p1.png, p2.png ... (needs pymupdf)
"""
import base64, hashlib, io, json, os, pathlib, platform, re, shutil, subprocess, sys, zipfile
HERE = pathlib.Path(__file__).resolve().parent
os.chdir(HERE); sys.path.insert(0, str(HERE))
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
b64 = lambda b: base64.b64encode(b).decode()
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')


def load():
    from lessons import COURSE, L
    c = dict(unit='Lesson', accent='#8C1D40', gold='#FFC627', voice='Microsoft Zira', rate=-1, say={}, lang='en-US')
    c.update(COURSE); c.setdefault('key', re.sub(r'\W+', '-', c['title'].lower()))
    return c, L


def spoken(c, t):
    """Text as the voice should say it. COURSE['say'] = {'SQL': 'S Q L'} replaces whole words only."""
    for a, b in c['say'].items():
        t = re.sub(r'(?<!\w)' + re.escape(a) + r'(?!\w)', lambda m: b, t)
    return t


def mp3(c, t):
    return pathlib.Path('aud') / (hashlib.sha1(f"{c['voice']}|{c['rate']}|{spoken(c, t)}".encode()).hexdigest()[:16] + '.mp3')


def image(n):
    return next((p for e in ('png', 'jpg', 'jpeg', 'webp') if (p := pathlib.Path('img') / f'{n}.{e}').exists()), None)


def scene_names():
    s = pathlib.Path('scenes.js').read_text(encoding='utf-8')
    if os.path.exists('scenes_custom.js'): s += '\n' + pathlib.Path('scenes_custom.js').read_text(encoding='utf-8')
    return set(re.findall(r'^\s*(\w+)\s*:\s*\(?\w*\)?\s*=>', s, re.M))


def facts():
    c, L = load(); bad, tot, names = [], 0, scene_names()
    for n, l in enumerate(L, 1):
        w = sum(len(b[0].split()) for b in l['b']); tot += w
        print(f"{n:2} {l['t'][:44]:44} {len(l['b']):2} beats {w:4} words  {w/135:.1f} min")
        for f in ('t', 'big', 'b', 'own', 'terms', 'qa'):
            if not l.get(f): bad.append(f'lesson {n}: "{f}" is missing or empty')
        if any(not isinstance(q, (list, tuple)) or len(q) != 2 for q in l.get('qa', [])): bad.append(f'lesson {n}: qa must be a list of (question, answer)')
        for k, (t, v) in enumerate(l['b']):
            at = f'lesson {n} beat {k}'
            if len(t.split()) > 70: bad.append(f'{at}: {len(t.split())} words, split it (the picture stays still too long)')
            if 'i' in v:
                if not image(v['i']): bad.append(f"{at}: img/{v['i']}.png not found")
                r = v.get('r')
                if r and (len(r) != 4 or r[0] < 0 or r[1] < 0 or r[0] + r[2] > 960 or r[1] + r[3] > 540): bad.append(f'{at}: box {r} is outside 960 x 540')
            elif v.get('d') not in names: bad.append(f"{at}: no scene called {v.get('d')}")
    print(f'total {tot} words, about {tot/135:.0f} minutes'); print('\n'.join('PROBLEM ' + x for x in bad) or 'no mistakes found')
    return not bad


def ffmpeg():
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError: return shutil.which('ffmpeg')


PS = r'''param($j)
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$o = Get-Content $j -Raw -Encoding UTF8 | ConvertFrom-Json
try { $s.SelectVoice($o.voice) } catch { "voice '$($o.voice)' not found, using the default. Installed:"; $s.GetInstalledVoices() | % { '  ' + $_.VoiceInfo.Name } }
$s.Rate = $o.rate
$f = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(22050, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
foreach ($x in $o.items) { $s.SetOutputToWaveFile($x.f, $f); $s.Speak($x.t) }
$s.SetOutputToNull(); $s.Dispose()
'''


def voice():
    c, L = load(); os.makedirs('aud', exist_ok=True); ff = ffmpeg()
    todo = {str(mp3(c, t)): spoken(c, t) for l in L for t, _ in l['b'] if not mp3(c, t).exists()}
    if not todo: print('voice: nothing new to record'); return
    if not ff: print('voice: ffmpeg is missing. Run: python -m pip install imageio-ffmpeg. Without it the page uses the browser voice.'); return
    raw = {m: str(pathlib.Path(m).with_suffix('.wav').resolve()) for m in todo}; sysn = platform.system()
    if sysn == 'Windows':
        pathlib.Path('tts.json').write_text(json.dumps(dict(voice=c['voice'], rate=c['rate'], items=[dict(f=raw[m], t=t) for m, t in todo.items()])), encoding='utf-8')
        pathlib.Path('tts.ps1').write_text(PS, encoding='ascii')
        subprocess.run([shutil.which('pwsh') or 'powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', 'tts.ps1', str(pathlib.Path('tts.json').resolve())], check=True)
    elif sysn == 'Darwin':
        for m, t in todo.items(): subprocess.run(['say', '-o', raw[m], '--data-format=LEI16@22050', t], check=True)
    elif shutil.which('espeak-ng'):
        for m, t in todo.items(): subprocess.run(['espeak-ng', '-s', '150', '-w', raw[m], t], check=True)
    else: print('voice: no speech program here. The page will use the browser voice.'); return
    for m in todo:
        subprocess.run([ff, '-nostdin', '-y', '-v', 'error', '-i', raw[m], '-af', 'loudnorm=I=-16', '-ar', '22050', '-ac', '1', '-b:a', '40k', m], check=True); os.remove(raw[m])
    print(f'voice: recorded {len(todo)} sentences')


def wide(n):
    """img/n padded to 16:9, so that boxes and zoom line up for any image shape"""
    from PIL import Image
    im = Image.open(image(n)).convert('RGB'); im.thumbnail((1920, 1920)); w, h = im.size
    W = max(w, round(h * 16 / 9)); H = round(W * 9 / 16); o = Image.new('RGB', (W, H), 'white'); o.paste(im, ((W - w) // 2, (H - h) // 2))
    return o


def ruler(n):
    from PIL import ImageDraw
    im = wide(n).resize((1920, 1080)); q = ImageDraw.Draw(im)
    for x in range(0, 960, 40): q.line((x * 2, 0, x * 2, 1080), fill='#ff0000' if x % 200 == 0 else '#ffb0b0'); q.text((x * 2 + 3, 2), str(x), fill='#d00000', font_size=20)
    for y in range(0, 540, 20): q.line((0, y * 2, 1920, y * 2), fill='#0000ff' if y % 100 == 0 else '#b8b8ff'); q.text((2, y * 2 + 1), str(y), fill='#0000d0', font_size=18)
    im.save(f'ruler_{n}.png'); print(f'ruler_{n}.png: x along the top, y down the left')


def page(sound=True):
    c, L = load(); pics = {v['i'] for l in L for _, v in l['b'] if 'i' in v}; IMG = {}
    for n in pics:
        f = io.BytesIO(); wide(n).save(f, 'JPEG', quality=85)
        IMG[n] = 'data:image/jpeg;base64,' + b64(f.getvalue())
    AUD = [['data:audio/mpeg;base64,' + b64(mp3(c, t).read_bytes()) if sound and mp3(c, t).exists() else '' for t, _ in l['b']] for l in L]
    out = [dict(l, s=[spoken(c, t) for t, _ in l['b']]) for l in L]
    sc = pathlib.Path('scenes.js').read_text(encoding='utf-8')
    if os.path.exists('scenes_custom.js'): sc = sc.replace('/*CUSTOM*/', pathlib.Path('scenes_custom.js').read_text(encoding='utf-8'))
    h = pathlib.Path('player.html').read_text(encoding='utf-8')
    for a, b in (('/*TITLE*/', c['title'].replace('<', '')), ('/*ACCENT*/', c['accent']), ('/*GOLD*/', c['gold']), ('/*SCENES*/', sc), ('/*COURSE*/', js({k: c[k] for k in c if k not in ('say', 'out', 'sources')})), ('/*L*/', js(out)), ('/*IMG*/', js(IMG)), ('/*AUD*/', js(AUD))): h = h.replace(a, b, 1)
    return c, h, sum(not a for x in AUD for a in x)


def build():
    c, h, silent = page(); o = pathlib.Path(c.get('out') or c['title'] + '.html'); o.parent.mkdir(parents=True, exist_ok=True); o.write_text(h, encoding='utf-8')
    print(f'build: {o.resolve()}  {len(h)/1e6:.1f} MB' + (f'  ({silent} sentences will use the browser voice)' if silent else ''))
    if c.get('sources'): tutor(c, o)


TEXT = set('.py .js .ts .html .css .md .txt .sql .json .yaml .yml .toml .ini .csv .tex .bib .ps1 .sh .bat .c .cpp .h .ino .java .cs .m .r .st .ipynb .xml .ttl'.split())
SKIP = re.compile(r'(^|/)(\.git|\.venv|venv|node_modules|__pycache__|\.env[^/]*|[^/]*secret[^/]*|[^/]*credential[^/]*|[^/]*password[^/]*|id_rsa[^/]*)(/|$)|\.(pem|key|pfx|p12)$', re.I)
SECRET = re.compile(r'''(?<=://)[^\s:/@'"]+:[^\s@'"]+(?=@)|(?<=SharedAccessKey=)[^\s;'"]+|(?<=sig=)[\w%+/=]{20,}|\b(sk-|ghp_|gho_|github_pat_|glsa_|xox[bap]-|AKIA|AIza|eyJ)[\w.\-]{12,}|(?<![\w+/])[A-Za-z0-9+/]{43}=|-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END|(?i:(?<=password=)|(?<=passwd=)|(?<=token=)|(?<=api_key=))[^\s;&'"(){}<$]{8,}''', re.S)


def text_of(p):
    e = p.suffix.lower()
    if e == '.pdf':
        import pymupdf; return '\n'.join(f'--- page {i}\n' + q.get_text() for i, q in enumerate(pymupdf.open(p), 1))
    if e in ('.docx', '.pptx'):
        import html; z = zipfile.ZipFile(p); num = lambda n: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', n)]
        return '\n'.join(f'--- {n}\n' + html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</(w|a):p>', '\n', z.read(n).decode('utf-8')))) for n in sorted(z.namelist(), key=num) if re.fullmatch(r'word/document\.xml|ppt/(slides|notesSlides)/\w+\.xml', n))
    return p.read_text(encoding='utf-8', errors='replace') if e in TEXT else None


def sources(dst='sources_check'):
    """Copy the learner's files as plain text, without secrets. A source is a file or a folder."""
    c, _ = load(); dst = pathlib.Path(dst); shutil.rmtree(dst, ignore_errors=True); n = tot = 0
    for s in map(pathlib.Path, c.get('sources', [])):
        if not s.exists(): print('PROBLEM source not found:', s); continue
        for p in sorted(x for x in s.rglob('*') if x.is_file()) if s.is_dir() else [s]:
            r = p.relative_to(s.parent).as_posix()
            if SKIP.search(r) or p.stat().st_size > 60e6: continue
            t = text_of(p)
            if not t or not t.strip(): continue
            t, hid = SECRET.subn('[REDACTED]', t[:400000]); r += '' if p.suffix.lower() in TEXT else '.txt'; o = dst / r
            if o.exists(): r = p.parent.name + '/' + r; o = dst / r                    # two files called README.md
            o.parent.mkdir(parents=True, exist_ok=True); o.write_text(t, encoding='utf-8')
            n += 1; tot += len(t); print(f'  {len(t):7} {r}' + (f'  ({hid} secrets removed)' if hid else ''))
    print(f'sources: {n} files, {tot/1000:.0f} thousand characters. Look at the list: is anything private in it?')


def tutor(c, o):
    """Put the teaching assistant next to the page: tutor/ and a file to double-click"""
    _, L = load(); t = o.resolve().parent / 'tutor'; t.mkdir(exist_ok=True); sources(t / 'sources')
    for f in ('tutor.py', 'tutor.md', 'interviewer.md'): shutil.copy(f, t / f)
    (t / 'course.json').write_text(json.dumps(dict(title=c['title'], unit=c['unit'], key=c['key'], say=c['say'], page=o.name, tutor_model=c.get('tutor_model', 'sonnet'), tutor_effort=c.get('tutor_effort', 'medium'), L=[{k: l[k] for k in ('t', 'big', 'b', 'own')} for l in L]), ensure_ascii=False), encoding='utf-8')
    if os.name == 'nt': (t.parent / 'Start with tutor.cmd').write_bytes(f'@echo off\r\ntitle Lessons with tutor\r\ncd /d "%~dp0tutor"\r\n"{sys.executable}" tutor.py\r\nif errorlevel 1 pause\r\n'.encode('mbcs'))
    else: f = t.parent / 'start_with_tutor.sh'; f.write_text(f'#!/bin/sh\ncd "$(dirname "$0")/tutor" && "{sys.executable}" tutor.py\n'); f.chmod(0o755)
    print('tutor: ready. Double-click "Start with tutor" in', t.parent)


def browser():
    g = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Google\Chrome\Application\chrome.exe',
         '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge']
    return next((p for p in g if os.path.exists(p)), None) or next((w for n in ('google-chrome', 'chromium', 'chromium-browser', 'msedge') if (w := shutil.which(n))), None)


GRID = '''<style>*{transition:none!important}#gr{position:absolute;left:0;top:0;width:1920px;display:grid;grid-template-columns:repeat(3,640px);z-index:9;background:#888}#stage,#gr .s{position:relative;aspect-ratio:16/9;overflow:hidden;background:#fff;width:640px!important;margin:0;border:1px solid #999}.lb{position:absolute;left:4px;top:0;color:red;font:bold 20px Arial;z-index:5}</style><pre id="pb"></pre><script>
const gr=document.createElement('div');gr.id='gr';const sn=new Set(),pb=[],tiny={};let c=0;L.forEach((x,a)=>x.b.forEach((q,k)=>{const j=JSON.stringify(q[1]);if(sn.has(j))return;sn.add(j);const i=c++,id=(a+1)+'.'+k;cur='';try{vis(q[1])}catch(e){pb.push(id+' scene failed: '+e.message);return}
if(q[1].d){const R=$('stage').getBoundingClientRect(),t=[...$('svg').querySelectorAll('text')].filter(e=>{for(let p=e.closest('[data-k]');p;p=p.parentElement.closest('[data-k]'))if(!p.classList.contains('v'))return false;if(+e.getAttribute('font-size')<14&&!tiny[id])tiny[id]=pb.push(id+' text is too small to read, shorten it: '+e.textContent);return e.textContent.trim()}).map(e=>[e.textContent,e.getBoundingClientRect()]);
t.forEach(([s,r],m)=>{if(r.left<R.left-1||r.right>R.right+1||r.top<R.top-1||r.bottom>R.bottom+1)pb.push(id+' text leaves the canvas: '+s);t.slice(m+1).forEach(([s2,r2])=>{const w=Math.min(r.right,r2.right)-Math.max(r.left,r2.left),h=Math.min(r.bottom,r2.bottom)-Math.max(r.top,r2.top);if(w>3&&h>5)pb.push(id+' text overlaps: '+s+' / '+s2)})})}
if(Math.floor(i/18)==PAGE){const n=$('stage').cloneNode(true);n.className='s';n.insertAdjacentHTML('beforeend','<div class=lb>'+id+'</div>');gr.append(n)}}));document.querySelector('.wrap').style.display='none';document.body.append(gr);$('pb').textContent='PB'+JSON.stringify([c,pb])+'BP'</script></body>'''


def check():
    br = browser()
    if not br: print('check: no Edge or Chrome found, open the page and look at every beat by hand'); return
    _, h, _ = page(sound=False); g = pathlib.Path('check.html'); n, p = 1, 0
    for old in pathlib.Path('.').glob('check_*.png'): old.unlink()
    base = [br, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1920,2160', '--virtual-time-budget=4000', f'--user-data-dir={HERE / "prof"}']
    while p * 18 < n:
        g.write_text(h.replace('</body>', GRID.replace('PAGE', str(p))), encoding='utf-8')
        if p == 0:
            d = subprocess.run(base + ['--dump-dom', g.resolve().as_uri()], capture_output=True, timeout=180).stdout.decode('utf-8', 'replace')
            m = re.findall(r'PB(\[.*?\])BP</pre>', d, re.S)
            if not m: print('check: the page did not run. Usually a JavaScript mistake in scenes_custom.js'); return
            import html; n, bad = json.loads(html.unescape(m[-1])); print('\n'.join('LOOK ' + x for x in bad) or 'check: no overlapping or cut text in the drawings')
        subprocess.run(base + [f'--screenshot={(HERE / f"check_{p + 1}.png")}', g.resolve().as_uri()], capture_output=True, timeout=180); p += 1
    g.unlink(); shutil.rmtree('prof', ignore_errors=True); print(f'check: {n} pictures on {p} sheets. Now LOOK at check_1.png to check_{p}.png, above all the highlight boxes on real images')


def pages(f):
    import pymupdf; os.makedirs('img', exist_ok=True); d = pymupdf.open(f)
    for i, q in enumerate(d, 1): q.get_pixmap(matrix=pymupdf.Matrix(1920 / q.rect.width, 1920 / q.rect.width)).save(f'img/p{i}.png')
    print(f'{len(d)} pages saved as img/p1.png ...')


if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == 'all':
        if facts(): voice(); build(); check()
        else: sys.exit('Fix the problems above first.')
    elif a in ('pages', 'ruler') and len(sys.argv) > 2: globals()[a](sys.argv[2])
    elif a in ('facts', 'voice', 'build', 'check', 'sources'): globals()[a]()
    else: print(__doc__)
