"""Put head.md and the seven kit files together into the master file. Run it after every change."""
import pathlib
K = pathlib.Path(__file__).resolve().parent; OUT = K.parent / 'NARRATED_LESSONS_MASTER.md'; o = (K / 'head.md').read_text(encoding='utf-8').rstrip() + '\n\n'
for f in ('kit.py', 'player.html', 'scenes.js', 'lessons.py', 'tutor.py', 'tutor.md', 'interviewer.md'):
    t = (K / f).read_text(encoding='utf-8').rstrip('\n') + '\n'; assert '````' not in t; o += f'````file:{f}\n{t}````\n\n'
OUT.write_text(o, encoding='utf-8', newline='\n'); print(OUT, len(o))
C = K.parent.parent / OUT.name          # a second copy one folder up, only if there already is one
if C.exists(): C.write_text(o, encoding='utf-8', newline='\n'); print('also', C)
