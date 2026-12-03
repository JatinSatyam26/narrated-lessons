"""Check that no real secret is in the tutor's copies. Run it inside the course folder after `python kit.py sources`:  python ../test/leak.py path/to/.env"""
import pathlib,re,sys
sys.path.insert(0,'.')
env=pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
vals={}
for x in env.splitlines():
    if '=' in x and not x.strip().startswith('#'):
        k,v=x.split('=',1); v=v.split(' #')[0].strip().strip('"\'')
        if re.search('KEY|TOKEN|PASS|URL|CONN|SECRET',k) and len(v)>=8: vals[k]=v
        for m in re.findall(r'://[^:/]+:([^@]+)@',v): vals[k+'(pw)']=m
t={p:p.read_text(encoding='utf-8',errors='replace') for p in pathlib.Path('sources_check').rglob('*') if p.is_file()}
print(len(vals),'secret values checked; found in:',[(k,p.name) for k,v in vals.items() for p,s in t.items() if v in s])
import kit
bad=['postgresql://u:Abcd1234@host/db','SharedAccessKey='+'A'*43+'=','glsa_'+'a1'*12,'password=hunter2hunter2']
print([kit.SECRET.sub('[REDACTED]',b) for b in bad])
