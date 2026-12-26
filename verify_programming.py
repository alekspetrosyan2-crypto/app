"""Verify original generated code where interpreters/compilers are available.
No downloaded or user code is executed. Run from project directory."""
import expand_programming as e
import subprocess, tempfile, pathlib, shutil, json, re, concurrent.futures, os
def run(t):
 rows=[r for lv in e.BANK[t].values() for r in lv]
 # C++ and Go compiled sample includes every template at multiple inputs.
 if t in ('C++','Go','Java'):rows=[r for n,r in enumerate(rows) if n%3==0 or n<8]
 with tempfile.TemporaryDirectory() as folder:
  p=pathlib.Path(folder); codes=[r['code'] for r in rows]
  if t=='Python':args=['python3','-c','\n'.join(codes)]
  elif t=='JavaScript':args=['node','-e','\n'.join(codes)]
  elif t=='Bash':args=['bash','-c','\n'.join('(\n'+c+'\n)' for c in codes)]
  elif t=='Perl':args=['perl','-e','\n'.join('{\n'+c+'\nprint "\\n";\n}' for c in codes)]
  elif t in ('C','C++'):
   h=set(); bodies=[]
   for c in codes:
    for line in c.splitlines():
     if line.startswith('#include'):h.add(line)
    b=re.search(r'int main\(.*?\)\s*\{([\s\S]*)\}',c)[1]
    bodies.append('{'+b+'\n'+('printf("\\n");' if t=='C' else 'std::cout << "\\n";')+'}')
   f=p/('x.c' if t=='C' else 'x.cpp');f.write_text('\n'.join(sorted(h))+'\nint main(){\n'+'\n'.join(bodies)+'\n}')
   exe=p/'x'
   subprocess.run(['gcc' if t=='C' else 'g++','-std=c11' if t=='C' else '-std=c++17',str(f),'-o',str(exe)],capture_output=True,check=True,timeout=120)
   args=[str(exe)]
  elif t=='Go':
   bodies=[];calls=[]
   for i,c in enumerate(codes):
    c=c.replace('package main\nimport "fmt"\n','').replace('func main()',f'func q{i}()')
    bodies.append(c);calls.append(f'q{i}();fmt.Println()')
   f=p/'main.go';f.write_text('package main\nimport "fmt"\n'+'\n'.join(bodies)+'\nfunc main(){\n'+'\n'.join(calls)+'\n}')
   args=['go','run',str(f)]
  elif t=='Java':
   bodies=[];calls=[]
   for i,c in enumerate(codes):
    expr=c.split('System.out.println(',1)[1].rsplit(');',1)[0]
    bodies.append(f'static void q{i}() {{ System.out.println({expr}); }}');calls.append(f'q{i}();')
   f=p/'Main.java';f.write_text('class Main{\n'+'\n'.join(bodies)+'\npublic static void main(String[] args){'+'\n'.join(calls)+'}}')
   args=['java',str(f)]
  try:proc=subprocess.run(args,capture_output=True,text=True,check=True,timeout=120)
  except subprocess.CalledProcessError as ex:raise RuntimeError(t+': '+str(ex.stderr)[:2000])
  out=proc.stdout.strip().splitlines()
  assert len(out)==len(rows),(t,len(out),len(rows),out[:5])
  for r,v in zip(rows,out):
   if v.strip()!=r['a']:raise ValueError((t,r['concept'],r['code'],r['a'],v))
  print(t,len(rows),'verified',flush=True)
  return t,len(rows)
if __name__=='__main__':
 go_available=shutil.which('go') and subprocess.run(['go','version'],capture_output=True).returncode==0
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
  jobs=[pool.submit(run,t) for t in ['Python','JavaScript','Bash','Perl','C','C++','Go','Java'] if (t!='Go' or go_available) and shutil.which({'Python':'python3','JavaScript':'node','Bash':'bash','Perl':'perl','C':'gcc','C++':'g++','Go':'go','Java':'java'}[t])]
  results={}
  for f in concurrent.futures.as_completed(jobs):
   try:t,n=f.result();results[t]=n
   except Exception as ex:print('FAIL',ex,flush=True)
  pathlib.Path('programming-verification.json').write_text(json.dumps(results,indent=2))
  assert len(results)==len(jobs)
