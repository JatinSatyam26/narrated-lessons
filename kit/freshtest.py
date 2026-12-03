"""Follow the master file from an empty temporary folder: unpack, build the example, a stress lesson, and ask the tutor one live question."""
import re, sys, os, json, tempfile, subprocess, pathlib
M = pathlib.Path(__file__).resolve().parent.parent; D = str(M / 'NARRATED_LESSONS_MASTER.md'); T = pathlib.Path(tempfile.mkdtemp(prefix='fresh_')); os.chdir(T); print(T)
s = open(D, encoding='utf-8').read(); run = lambda *a: subprocess.run([sys.executable, *a], check=True)
open('unpack.py', 'w', encoding='utf-8').write(re.search(r'```python\n(import re, sys.*?)\n```\n', s, re.S)[1])
run('unpack.py', D); run('kit.py', 'all')
import pymupdf; pdf = pymupdf.open(); pdf.new_page().insert_textbox((60, 60, 530, 780), 'A portrait page for the test. ' * 60); pdf.save('notes.pdf')
run('kit.py', 'pages', 'notes.pdf')
__import__('shutil').copy(M / 'project course/img/s4.png', 'img/s4.png'); run('kit.py', 'ruler', 's4'); run('kit.py', 'ruler', 'p1')
x = open('lessons.py', encoding='utf-8').read()
x = x.replace("L = [\n", """LT='A quite long description that a future session might write without thinking about the size of the box'
L = [
 dict(t='Stress test', big='Long words, real images, own drawing', b=[
  ("A close up of a slide row.", i('s4',64,367,452,42)), ("A portrait page.", i('p1',280,30,400,120)), ("Whole picture.", i('p1')),
  ("My own drawing.", d('pump',2,title='Own drawing')),
  ("Long text one.", d('flow',0,title=LT,boxes=[['Identification',LT]]*5,notes=[LT])), ("Two.", d('stack',0,title=LT,layers=[['Infrastructure',LT]]*6,notes=[LT])),
  ("Three.", d('cards',0,title=LT,cards=[['Responsibilities',LT]]*6,notes=[LT])), ("Four.", d('compare',0,title=LT,left=['Responsibilities',[LT]*5],right=['B',[LT]*5],notes=[LT])),
  ("Five.", d('analogy',0,title=LT,rows=[['Configuration management',LT]]*5,notes=[LT])), ("Six.", d('timeline',0,title=LT,events=[['September 2025',LT]]*6,notes=[LT])),
  ("Seven.", d('loop',0,title=LT,steps=['Configuration management']*6,middle=LT,notes=[LT])), ("Eight.", d('branch',0,title=LT,q=LT,yes=LT,no=LT,notes=[LT])),
  ("Nine.", d('formula',4,title=LT,formula=LT,lines=[LT]*4,notes=['','','','',LT])), ("Ten.", d('bars',0,title=LT,unit=' hours',bars=[['Configuration management',1200+j] for j in range(7)],notes=[LT])),
  ("Eleven.", d('code',1,title=LT,code=['    '+LT]*12,focus=[[2]],notes=['',LT])), ("Twelve.", d('funnel',0,title=LT,inn=LT,middle='Classification',out=LT,notes=[LT])),
  ("Thirteen.", d('number',1,number='1,234,567',label=LT,meaning=LT)), ("Fourteen.", d('ribbon',0,title=LT,parts=[['Configuration',1],['Wait',12]],lines=[LT]))],
  own='x', terms=[('a <b>','c & d')], qa=[('q','a')]),
""", 1)
open('lessons.py', 'w', encoding='utf-8').write(x); open('scenes_custom.js', 'w', encoding='utf-8').write(re.search(r'```js\n(.*?)\n```\n', s, re.S)[1])

os.makedirs('src'); open('src/oven.py', 'w').write("API = 'sk-abcdefghijklmnop1234'\ndef ready(size_before, size_now, minutes):\n    # a warm kitchen is faster, so time alone never decides\n    return size_now >= 1.8 * size_before and minutes >= 25\n")
open('src/.env', 'w').write('PASSWORD=do-not-copy-me'); x = open('lessons.py', encoding='utf-8').read(); assert x.count('sources=[]') == 1
open('lessons.py', 'w', encoding='utf-8').write(x.replace('sources=[]', "sources=['src']").replace("out='Example lessons.html'", "out='out/Lessons.html'"))
run('kit.py', 'all'); all_ = ''.join(p.read_text(encoding='utf-8') for p in pathlib.Path('out/tutor/sources').rglob('*') if p.is_file())
print('secrets hidden:', 'sk-abc' not in all_ and 'do-not-copy' not in all_, '| files:', sorted(p.name for p in pathlib.Path('out').iterdir()))
os.chdir('out/tutor'); sys.path.insert(0, '.'); import tutor
def show(o): print(json.dumps(o, ensure_ascii=False)[:330]) if 'sec' not in o or 'beat' in o else None
tutor.ask(dict(q='How exactly does my program decide that the dough is ready?', l=1, b=0, parent=''), show)
print('-- interviewer'); tutor.plan(dict(who='examiner', n=2, l=-1), show)
tutor.judge(dict(who='examiner', q='When is the dough ready?', points=[], files=['src/oven.py'], answer='After 25 minutes it is always ready.', secs=5, spoken=True), show)
