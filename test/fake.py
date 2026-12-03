import json,sys,time
q=sys.stdin.read()
def ev(o): print(json.dumps(o),flush=True)
if 'LOGIN' in q: ev(dict(type='result',is_error=True,result='Failed to authenticate: OAuth session expired')); sys.exit(1)
ev(dict(type='assistant',message=dict(content=[dict(type='tool_use',name='Read',input=dict(file_path='x/wafercell/derive.py'))])))
time.sleep(2)
out=[dict(title='Boring or important',big='How does the edge decide?'),
 dict(say='First part of the test answer.',d='flow',k=1,p=dict(title='T',boxes=[['Old','a'],['New','b']])),
 dict(say='Second part, same drawing, MQTT here.',d='flow',k=2),
 dict(say='A drawing that does not exist. It should become a sentence.',d='nonsense',k=1,p={}),
 dict(say='A broken drawing. Also a sentence.',d='bars',k=0,p=dict(bars='oops')),
 dict(say='A picture from the lessons.',show='3.3'),
 dict(own='I compare old and new <b>.',terms=[['Event','A change']],qa=[['Q?','A.']],sources=['wafercell/derive.py'])]
for n,o in enumerate(out):
    s=json.dumps(o)+'\n'
    for i in range(0,len(s),25): ev(dict(type='stream_event',event=dict(type='content_block_delta',delta=dict(type='text_delta',text=s[i:i+25])))); time.sleep(.02)
    if n==1 and 'SLOW' in q: time.sleep(9)
ev(dict(type='result',is_error=False,result='ok'))
