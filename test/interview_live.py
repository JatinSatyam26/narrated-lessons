"""Live test of the interviewer's judging (uses your Claude limit). Run it inside a COPY of the project course's tutor/ folder: at the end it deletes the saved interviews there."""
import json, sys, time
sys.path.insert(0, '.'); import tutor
def run(f, a):
    out, t0 = [], time.time()
    def emit(o):
        if 'sec' not in o: out.append(o); print(f'{time.time() - t0:5.1f}s', json.dumps(o, ensure_ascii=False)[:1900])
    f(a, emit); return out
print('== questions'); items = [o['item'] for o in run(tutor.plan, dict(who='professor', n=4, l=-1, old=['Why did you use MQTT?'])) if 'item' in o]
E = dict(who='job', spoken=True, secs=35, files=['wafercell/derive.py'])
Q = 'How does your edge program decide which readings to keep?'
T = [('good answer, broken transcript', Q, 'so um my program it compare every new reading with the last one ten times a second and it make an event only when the step change or a fault come or go or the camera give result or the P L C stop answering so the same numbers again are thrown away and every event carry the full snapshot so you can check it', E),
     ('claims the work of others', 'What did you build yourself in this project?', 'I built the whole robot cell, I programmed the PLC and the two robots, and then I also made the dashboard and the cloud part.', dict(E, files=['README.md'])),
     ('false claim', 'What happens when the internet goes down?', 'Then the events are lost for that time, but when the internet comes back it continues with new events.', dict(E, files=['edge/edge_node.py'])),
     ('does not know', 'What is the difference between QoS 0 and QoS 1?', 'I do not know this one sorry', dict(E, files=['edge/edge_node.py'], secs=4)),
     ('experience not in the files', 'Tell me about a time you disagreed with a teammate.', 'Once a teammate wanted to poll the robot directly and I said it is risky. We tested and then we agreed.', dict(E, files=[]))]
done = []
for name, q, ans, e in T:
    print('\n==', name); r = run(tutor.judge, dict(e, q=q, answer=ans, points=[]))
    j = [o['judged'] for o in r if 'judged' in o]; done.append(dict(q=q, answer=ans, lesson=6, **j[0])) if j else None
print('\n== report'); run(tutor.report, dict(who='job', items=done)); tutor.TALKS.unlink()
