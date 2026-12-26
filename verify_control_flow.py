"""Run only locally authored exercises (not API or learner code).
Compile available C/C++/Go and execute Python/JS/Bash/Perl/SQLite. No runtime needed by web app."""
import json, pathlib, subprocess, re, tempfile, shutil, sqlite3, sys
import build_control_flow as b
def traces(topic):
    return [r for rows in b.BANK[topic].values() for r in rows if 'solution' not in r]
def run(args):
    try: return subprocess.run(args,check=True,capture_output=True,text=True,timeout=90).stdout.splitlines()
    except subprocess.CalledProcessError as e: raise RuntimeError(e.stderr[:2000]) from None
def compare(topic,rows,values):
    assert len(rows)==len(values),(topic,len(rows),len(values))
    for row,value in zip(rows,values):
        assert str(value).strip()==row['a'],(topic,row['code'],row['a'],value)
    print(topic,len(rows),'executed and verified',flush=True)
    return len(rows)
verified={}
rows=traces('Python')
values=[]
for r in rows:
    env={};exec(compile(r['code'],'<original Python exercise>','exec'),env);values.append(env['result'])
verified['Python']=compare('Python',rows,values)
rows=traces('SQL')
with sqlite3.connect(':memory:') as db:
    verified['SQL']=compare('SQL',rows,[db.execute(r['code']).fetchone()[0] for r in rows])
if shutil.which('node'):
    rows=traces('JavaScript')
    source='(async()=>{\n'+'\n'.join('{\n'+r['code']+'\nconsole.log(result);\n}' for r in rows)+'\n})()'
    verified['JavaScript']=compare('JavaScript',rows,run(['node','-e',source]))
if shutil.which('bash'):
    rows=traces('Bash');source='\n'.join('(\n'+r['code']+'\nprintf "%s\\n" "$result"\n)' for r in rows)
    verified['Bash']=compare('Bash',rows,run(['bash','-c',source]))
if shutil.which('perl'):
    rows=traces('Perl')
    source='\n'.join('{\n'+re.sub(r'\bf\b','f'+str(i),r['code'])+'\nprint "$result\\n";\n}' for i,r in enumerate(rows))
    verified['Perl']=compare('Perl',rows,run(['perl','-e',source]))
with tempfile.TemporaryDirectory() as tmp:
    folder=pathlib.Path(tmp)
    for topic,cc,extension in [('C','gcc','c'),('C++','g++','cpp')]:
        if not shutil.which(cc):continue
        rows=[r for r in traces(topic) if 'int main' in r['code']]
        units=[]
        for i,r in enumerate(rows):
            c=re.sub(r'\bf\b','f'+str(i),r['code'])
            c=re.sub(r'(?m)^#include.*\n','',c)
            c=re.sub(r'int main\([^)]*\)',f'int q{i}()',c)
            a=c.rfind('}');c=c[:a]+('\nprintf("%d\\n",result);return 0;\n' if topic=='C' else '\nstd::cout << result << "\\n";return 0;\n')+c[a:]
            units.append(c)
        f=folder/('all.'+extension);exe=folder/'exec'
        f.write_text(('#include <stdio.h>\n' if topic=='C' else '#include <iostream>\n')+'\n'.join(units)+'\nint main(){'+''.join(f'q{i}();' for i in range(len(rows)))+'return 0;}')
        subprocess.run([cc,'-std=c11' if topic=='C' else '-std=c++17',str(f),'-o',str(exe)],check=True,capture_output=True,timeout=60)
        verified[topic]=compare(topic,rows,run([str(exe)]))
    if shutil.which('go') and subprocess.run(['go','version'],capture_output=True).returncode==0:
        rows=traces('Go');units=[]
        for i,r in enumerate(rows):
            c=re.sub(r'\bf\b','f'+str(i),r['code']).replace('package main','').replace('func main()',f'func q{i}()').replace('_ = result','fmt.Println(result)')
            units.append(c)
        f=folder/'main.go';f.write_text('package main\nimport "fmt"\n'+'\n'.join(units)+'\nfunc main(){\n'+'\n'.join(f'q{i}()' for i in range(len(rows)))+'\n}')
        verified['Go']=compare('Go',rows,run(['go','run',str(f)]))
    if shutil.which('rustc'):
        rows=[r for r in traces('Rust') if 'fn main()' in r['code']]
        units=[]
        for i,r in enumerate(rows):
            c=re.sub(r'\bf\b','f'+str(i),r['code']).replace('fn main()',f'fn q{i}()')
            a=c.rfind('}');units.append(c[:a]+'\nprintln!("{}",result);\n'+c[a:])
        f=folder/'main.rs';exe=folder/'rust-exec';f.write_text('\n'.join(units)+'\nfn main(){'+''.join(f'q{i}();' for i in range(len(rows)))+'}')
        subprocess.run(['rustc',str(f),'-o',str(exe)],check=True,capture_output=True,timeout=60)
        verified['Rust']=compare('Rust',rows,run([str(exe)]))
# A completion must reconstruct exactly the reference and provide a unique correct choice.
for topic,levels in b.BANK.items():
    for level,rows in levels.items():
        for row in rows:
            if 'solution' in row:
                assert row['code'].replace('____',row['a'])==row['solution'],(topic,row)
counts={topic:{level:len(rows) for level,rows in levels.items()} for topic,levels in b.BANK.items()}
pathlib.Path('control-flow-verification.json').write_text(json.dumps({'added':counts,'runtime_verified':verified,'runtime_not_tested':[t for t in b.topics if t not in verified]},indent=2))
print('Verified total:',sum(verified.values()),'new quiz rows:',sum(sum(v.values()) for v in counts.values()))
