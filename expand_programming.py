"""Original, deterministic programming exercises. Inputs vary; no external code is run.
Each template is a language-specific code trace, not a translation of another language's syntax.
All answers are computed by a separate Python reference model.
"""
import json,random, pathlib, collections, re, hashlib
ROOT=pathlib.Path(__file__).parent
TOPICS=json.loads((ROOT/'topics.json').read_text())[:30]
BANK={t:{l:[] for l in ('easy','medium','hard')} for t in TOPICS}
# Vector dialects: use each language's own collection operations, with zero-based model indices.
# Placeholders: A = collection expression, I = index/amount, N = operand.
D={}
def dialect(t,arr,print_,**ops):D[t]=(arr,print_,ops)
dialect('Python','[{V}]','print({E})',length='len({A})',at='({A})[{I}]',sum='sum({A})',min='min({A})',max='max({A})',sort='sorted({A})',rev='list(reversed({A}))',take='({A})[:{I}]',drop='({A})[{I}:]',add='[v+{N} for v in {A}]',square='[v*v for v in {A}]',mul='[v*{N} for v in {A}]',gt='[v for v in {A} if v>{N}]',even='[v for v in {A} if v%2==0]',eq='[v for v in {A} if v=={N}]')
for t in ['JavaScript','TypeScript']:
 dialect(t,'([{V}] as number[])' if t=='TypeScript' else '[{V}]','console.log({E});',length='({A}).length',at='({A})[{I}]',sum='({A}).reduce((s,v)=>s+v,0)',min='Math.min(...({A}))',max='Math.max(...({A}))',sort='({A}).slice().sort((a,b)=>a-b)',rev='({A}).slice().reverse()',take='({A}).slice(0,{I})',drop='({A}).slice({I})',add='({A}).map(v=>v+{N})',square='({A}).map(v=>v*v)',mul='({A}).map(v=>v*{N})',gt='({A}).filter(v=>v>{N})',even='({A}).filter(v=>v%2===0)',eq='({A}).filter(v=>v==={N})')
dialect('C#','new int[] {{ {V} }}','using System;\nusing System.Linq;\nConsole.WriteLine({E});',length='({A}).Count()',at='({A}).ElementAt({I})',sum='({A}).Sum()',min='({A}).Min()',max='({A}).Max()',sort='({A}).OrderBy(v=>v)',rev='({A}).Reverse()',take='({A}).Take({I})',drop='({A}).Skip({I})',add='({A}).Select(v=>v+{N})',square='({A}).Select(v=>v*v)',mul='({A}).Select(v=>v*{N})',gt='({A}).Where(v=>v>{N})',even='({A}).Where(v=>v%2==0)',eq='({A}).Where(v=>v=={N})')
dialect('Ruby','[{V}]','puts({E})',length='({A}).length',at='({A})[{I}]',sum='({A}).sum',min='({A}).min',max='({A}).max',sort='({A}).sort',rev='({A}).reverse',take='({A}).take({I})',drop='({A}).drop({I})',add='({A}).map {{ |v| v+{N} }}',square='({A}).map {{ |v| v*v }}',mul='({A}).map {{ |v| v*{N} }}',gt='({A}).select {{ |v| v>{N} }}',even='({A}).select {{ |v| v.even? }}',eq='({A}).select {{ |v| v=={N} }}')
dialect('Kotlin','listOf({V})','println({E})',length='({A}).size',at='({A})[{I}]',sum='({A}).sum()',min='({A}).minOrNull()!!',max='({A}).maxOrNull()!!',sort='({A}).sorted()',rev='({A}).reversed()',take='({A}).take({I})',drop='({A}).drop({I})',add='({A}).map {{ it+{N} }}',square='({A}).map {{ it*it }}',mul='({A}).map {{ it*{N} }}',gt='({A}).filter {{ it>{N} }}',even='({A}).filter {{ it%2==0 }}',eq='({A}).filter {{ it=={N} }}')
dialect('Swift','[{V}]','print({E})',length='({A}).count',at='Array({A})[{I}]',sum='({A}).reduce(0,+)',min='({A}).min()!',max='({A}).max()!',sort='({A}).sorted()',rev='Array(({A}).reversed())',take='Array(({A}).prefix({I}))',drop='Array(({A}).dropFirst({I}))',add='({A}).map {{ $0+{N} }}',square='({A}).map {{ $0*$0 }}',mul='({A}).map {{ $0*{N} }}',gt='({A}).filter {{ $0>{N} }}',even='({A}).filter {{ $0%2==0 }}',eq='({A}).filter {{ $0=={N} }}')
dialect('Dart','<int>[{V}]','void main() {{ print({E}); }}',length='({A}).length',at='({A}).elementAt({I})',sum='({A}).fold<int>(0,(s,v)=>s+v)',min='({A}).reduce((a,b)=>a<b?a:b)',max='({A}).reduce((a,b)=>a>b?a:b)',sort='(({A}).toList()..sort())',rev='({A}).toList().reversed',take='({A}).take({I})',drop='({A}).skip({I})',add='({A}).map((v)=>v+{N})',square='({A}).map((v)=>v*v)',mul='({A}).map((v)=>v*{N})',gt='({A}).where((v)=>v>{N})',even='({A}).where((v)=>v.isEven)',eq='({A}).where((v)=>v=={N})')
dialect('Scala','List({V})','println({E})',length='({A}).length',at='({A})({I})',sum='({A}).sum',min='({A}).min',max='({A}).max',sort='({A}).sorted',rev='({A}).reverse',take='({A}).take({I})',drop='({A}).drop({I})',add='({A}).map(_+{N})',square='({A}).map(v=>v*v)',mul='({A}).map(_*{N})',gt='({A}).filter(_>{N})',even='({A}).filter(_%2==0)',eq='({A}).filter(_=={N})')
dialect('Haskell','[{V}]','main = print ({E})',length='length ({A})',at='({A}) !! {I}',sum='sum ({A})',min='minimum ({A})',max='maximum ({A})',sort='sort ({A})',rev='reverse ({A})',take='take {I} ({A})',drop='drop {I} ({A})',add='map (+{N}) ({A})',square='map (\\v -> v*v) ({A})',mul='map (*{N}) ({A})',gt='filter (>{N}) ({A})',even='filter even ({A})',eq='filter (=={N}) ({A})')
dialect('Elixir','[{V}]','IO.puts({E})',length='length({A})',at='Enum.at({A}, {I})',sum='Enum.sum({A})',min='Enum.min({A})',max='Enum.max({A})',sort='Enum.sort({A})',rev='Enum.reverse({A})',take='Enum.take({A}, {I})',drop='Enum.drop({A}, {I})',add='Enum.map({A}, &(&1+{N}))',square='Enum.map({A}, &(&1*&1))',mul='Enum.map({A}, &(&1*{N}))',gt='Enum.filter({A}, &(&1>{N}))',even='Enum.filter({A}, &(rem(&1,2)==0))',eq='Enum.filter({A}, &(&1=={N}))')
dialect('Julia','[{V}]','println({E})',length='length({A})',at='({A})[{J}]',sum='sum({A})',min='minimum({A})',max='maximum({A})',sort='sort({A})',rev='reverse({A})',take='({A})[1:{I}]',drop='({A})[{J}:end]',add='({A}) .+ {N}',square='({A}) .^ 2',mul='({A}) .* {N}',gt='filter(v -> v>{N}, {A})',even='filter(iseven, {A})',eq='filter(v -> v=={N}, {A})')
dialect('R','c({V})','cat({E})',length='length({A})',at='({A})[{J}]',sum='sum({A})',min='min({A})',max='max({A})',sort='sort({A})',rev='rev({A})',take='head({A}, {I})',drop='tail({A}, -{I})',add='({A})+{N}',square='({A})^2',mul='({A})*{N}',gt='Filter(function(v) v>{N}, {A})',even='Filter(function(v) v%%2==0, {A})',eq='Filter(function(v) v=={N}, {A})')
dialect('PHP','[{V}]','<?php echo {E}; ?>',length='count({A})',at='({A})[{I}]',sum='array_sum({A})',min='min({A})',max='max({A})',sort='(function($x){{sort($x);return $x;}})({A})',rev='array_reverse({A})',take='array_slice({A},0,{I})',drop='array_slice({A},{I})',add='array_map(fn($v)=>$v+{N},{A})',square='array_map(fn($v)=>$v*$v,{A})',mul='array_map(fn($v)=>$v*{N},{A})',gt='array_values(array_filter({A},fn($v)=>$v>{N}))',even='array_values(array_filter({A},fn($v)=>$v%2===0))',eq='array_values(array_filter({A},fn($v)=>$v==={N}))')
# MATLAB: use function handles for selection, and helpers for indexing intermediate vectors.
dialect('MATLAB','[{V}]','pick = @(v,i) v(i);\nselect = @(v,p) v(p(v));\ndisp({E})',length='numel({A})',at='pick({A},{J})',sum='sum({A})',min='min({A})',max='max({A})',sort='sort({A})',rev='fliplr({A})',take='pick({A},1:{I})',drop='pick({A},{J}:numel({A}))',add='({A})+{N}',square='({A}).^2',mul='({A}).*{N}',gt='select({A},@(v) v>{N})',even='select({A},@(v) mod(v,2)==0)',eq='select({A},@(v) v=={N})')
# PowerShell array pipeline with explicit array wrapping to keep single-element results arrays.
dialect('PowerShell','@({V})','Write-Output ({E})',length='@({A}).Count',at='@({A})[{I}]',sum='(({A}) | Measure-Object -Sum).Sum',min='(({A}) | Measure-Object -Minimum).Minimum',max='(({A}) | Measure-Object -Maximum).Maximum',sort='@(({A}) | Sort-Object)',rev='@(({A}) | Select-Object -Last {I})',take='@(({A}) | Select-Object -First {I})',drop='@(({A}) | Select-Object -Skip {I})',add='@(({A}) | ForEach-Object {{ $_ + {N} }})',square='@(({A}) | ForEach-Object {{ $_ * $_ }})',mul='@(({A}) | ForEach-Object {{ $_ * {N} }})',gt='@(({A}) | Where-Object {{ $_ -gt {N} }})',even='@(({A}) | Where-Object {{ $_ % 2 -eq 0 }})',eq='@(({A}) | Where-Object {{ $_ -eq {N} }})')
# Perl uses array refs to make composition explicit; List::Util is core.
dialect('Perl','[{V}]','use List::Util qw(sum0 min max);\nprint({E});',length='scalar(@{{{A}}})',at='({A})->[{I}]',sum='sum0(@{{{A}}})',min='min(@{{{A}}})',max='max(@{{{A}}})',sort='[sort {{$a <=> $b}} @{{{A}}}]',rev='[reverse @{{{A}}}]',take='[@{{{A}}}[0..{K}]]',drop='[do {{ my @x=@{{{A}}}; @x[{I}..$#x] }}]',add='[map {{$_+{N}}} @{{{A}}}]',square='[map {{$_*$_}} @{{{A}}}]',mul='[map {{$_*{N}}} @{{{A}}}]',gt='[grep {{$_>{N}}} @{{{A}}}]',even='[grep {{$_%2==0}} @{{{A}}}]',eq='[grep {{$_=={N}}} @{{{A}}}]')
# Rust iterators collected into Vec, with copied integer items.
dialect('Rust','vec![{V}]','fn main() {{ println!("{{}}", {E}); }}',length='({A}).len()',at='({A})[{I}]',sum='({A}).iter().copied().sum::<i32>()',min='*({A}).iter().min().unwrap()',max='*({A}).iter().max().unwrap()',sort='{{ let mut v={A}; v.sort(); v }}',rev='({A}).into_iter().rev().collect::<Vec<i32>>()',take='({A}).into_iter().take({I}).collect::<Vec<i32>>()',drop='({A}).into_iter().skip({I}).collect::<Vec<i32>>()',add='({A}).into_iter().map(|v|v+{N}).collect::<Vec<i32>>()',square='({A}).into_iter().map(|v|v*v).collect::<Vec<i32>>()',mul='({A}).into_iter().map(|v|v*{N}).collect::<Vec<i32>>()',gt='({A}).into_iter().filter(|&v|v>{N}).collect::<Vec<i32>>()',even='({A}).into_iter().filter(|&v|v%2==0).collect::<Vec<i32>>()',eq='({A}).into_iter().filter(|&v|v=={N}).collect::<Vec<i32>>()')
# C++20 ranges are not required: use simple local lambdas and std::vector algorithms.
dialect('C++','std::vector<int>{{{V}}}','#include <iostream>\n#include <vector>\n#include <algorithm>\n#include <numeric>\nint main() {{ std::cout << ({E}); }}',length='({A}).size()',at='({A}).at({I})',sum='([](auto v){{return std::accumulate(v.begin(),v.end(),0);}})({A})',min='([](auto v){{return *std::min_element(v.begin(),v.end());}})({A})',max='([](auto v){{return *std::max_element(v.begin(),v.end());}})({A})',sort='([](auto v){{std::sort(v.begin(),v.end());return v;}})({A})',rev='([](auto v){{std::reverse(v.begin(),v.end());return v;}})({A})',take='([](auto v){{v.resize({I});return v;}})({A})',drop='([](auto v){{v.erase(v.begin(),v.begin()+{I});return v;}})({A})',add='([](auto v){{for(auto &x:v)x+={N};return v;}})({A})',square='([](auto v){{for(auto &x:v)x*=x;return v;}})({A})',mul='([](auto v){{for(auto &x:v)x*={N};return v;}})({A})',gt='([](auto v){{v.erase(std::remove_if(v.begin(),v.end(),[](int x){{return x<={N};}}),v.end());return v;}})({A})',even='([](auto v){{v.erase(std::remove_if(v.begin(),v.end(),[](int x){{return x%2!=0;}}),v.end());return v;}})({A})',eq='([](auto v){{v.erase(std::remove_if(v.begin(),v.end(),[](int x){{return x!={N};}}),v.end());return v;}})({A})')
# A small Java stream expression DSL.
dialect('Java','java.util.stream.IntStream.of({V})','class Main {{ public static void main(String[] args) {{ System.out.println({E}); }} }}',length='({A}).count()',at='({A}).skip({I}).findFirst().orElseThrow()',sum='({A}).sum()',min='({A}).min().orElseThrow()',max='({A}).max().orElseThrow()',sort='({A}).sorted()',rev='java.util.stream.IntStream.of(reverse(({A}).toArray()))',take='({A}).limit({I})',drop='({A}).skip({I})',add='({A}).map(v->v+{N})',square='({A}).map(v->v*v)',mul='({A}).map(v->v*{N})',gt='({A}).filter(v->v>{N})',even='({A}).filter(v->v%2==0)',eq='({A}).filter(v->v=={N})')
def emit(t,expr):
 arr,prt,ops=D[t]
 def render(x):
  op=x[0]
  if op=='list':return arr.format(V=','.join(map(str,x[1])))
  a=render(x[1]); n=x[2] if len(x)>2 else 0
  if t=='Java' and op=='rev':
   # Reverse stream by array and range, no unstated helper.
   return 'java.util.stream.IntStream.of(new Object(){int[] r(int[] a){for(int i=0,j=a.length-1;i<j;i++,j--){int v=a[i];a[i]=a[j];a[j]=v;}return a;}}.r(('+a+').toArray()))'
  if t=='PowerShell' and op=='rev':
   return '@((@('+a+'))[(@('+a+').Count-1)..0])'
  return ops[op].format(A=a,I=n,J=n+1,K=n-1,N=n)
 code=prt.format(E=render(expr))
 if t=='Haskell' and 'sort (' in code:code='import Data.List (sort)\n'+code
 return code
def val(x):
 op=x[0]
 if op=='list':return x[1]
 a=val(x[1]);n=x[2] if len(x)>2 else 0
 if op=='length':return len(a)
 if op=='at':return a[n]
 if op=='sum':return sum(a)
 if op=='min':return min(a)
 if op=='max':return max(a)
 if op=='sort':return sorted(a)
 if op=='rev':return a[::-1]
 if op=='take':return a[:n]
 if op=='drop':return a[n:]
 if op=='add':return [i+n for i in a]
 if op=='square':return [i*i for i in a]
 if op=='mul':return [i*n for i in a]
 if op=='gt':return [i for i in a if i>n]
 if op=='even':return [i for i in a if i%2==0]
 if op=='eq':return [i for i in a if i==n]
 raise ValueError(op)
def add(t,l,c,code,answer,wrong=(),kind='output'):
 a=str(answer); opts=[a]
 for item in list(wrong)+([answer+1,answer-1,answer+2,answer*2,0,answer+3] if isinstance(answer,int) else []):
  item=str(item)
  if item not in opts:opts.append(item)
  if len(opts)==4:break
 if len(opts)!=4:raise ValueError((t,c,a,opts))
 # Same code must not appear twice in one tier.
 if any(r['code']==code and r['kind']==kind for r in BANK[t][l]):return
 BANK[t][l].append(dict(topic=t,level=l,concept=c,kind=kind,code=code,a=a,options=opts,source='CodeAndOS · original practice',variant=True))
def vector():
 for t in D:
  for j in range(14):
   r=random.Random(7500+j)
   a=[r.randint(1,15) for _ in range(4+j%4)]
   a[j%len(a)]=2*(1+j%5) # guarantee an even item
   a[-1]=2*(1+(j*3)%7) # also in every non-empty suffix
   x=('list',a); n=1+j%3; k=1+j%(len(a)-1); m=a[j%len(a)]
   E=[
   ('length',('length',x)),('index',('at',x,k)),('first-item',('at',x,0)),('last-item',('at',x,len(a)-1)),
   ('sum',('sum',x)),('minimum',('min',x)),('maximum',('max',x)),('occurrences',('length',('eq',x,m)))]
   M=[
   ('mapping',('sum',('add',x,n))),('filtering',('sum',('even',x))),('ordering',('at',('sort',x),k)),('reversal',('at',('rev',x),k)),
   ('prefix',('sum',('take',x,k))),('suffix',('sum',('drop',x,k))),('predicate',('length',('gt',x,n))),('squares',('sum',('square',x)))]
   H=[
   ('filter-transform',('sum',('square',('even',x)))),('sorted-prefix',('sum',('take',('sort',x),k))),('sorted-suffix',('sum',('drop',('sort',x),k))),
   ('map-filter',('length',('gt',('mul',x,n+1),m))),('reverse-slice',('at',('drop',('rev',x),k),0)),
   ('nested-map',('sum',('mul',('add',x,n),n+1))),('slice-filter',('sum',('even',('drop',x,k)))),('composed-order',('at',('rev',('sort',('square',x))),k))]
   for l,seq in [('easy',E),('medium',M),('hard',H)]:
    for c,e in seq:
     ans=val(e)
     add(t,l,c,emit(t,e),ans,[sum(a),len(a),a[0],a[-1],m,n])
vector()
# Imperative languages have idiomatic loops and native array syntax instead of invented collection APIs.
def imperative():
 for t in ['C','Go','Lua','Bash','Zig','Solidity']:
  for j in range(14):
   r=random.Random(9300+j); a=[r.randrange(1,16) for _ in range(4+j%4)]; n=len(a); k=j%(n-1)+1; p=2+j%5
   def render(c,l,initial,body,answer,nested=False):
    # body: list of instructions (assign/add/if), rendered as actual source.
    if t=='C':pre=f'#include <stdio.h>\nint main(void) {{\n  int a[]={{ {",".join(map(str,a))} }};\n  int n=sizeof a/sizeof a[0];\n  int s={initial};'; post='\n  printf("%d",s);\n}'
    elif t=='Go':pre=f'package main\nimport "fmt"\nfunc main() {{\n a:=[]int{{{",".join(map(str,a))}}}; n:=len(a); s:={initial};';post='\n fmt.Print(s)\n}'
    elif t=='Lua':pre=f'local a={{{",".join(map(str,a))}}}\nlocal n=#a\nlocal s={initial}';post='\nprint(s)'
    elif t=='Bash':pre=f'a=({" ".join(map(str,a))})\nn=${{#a[@]}}\ns={initial}';post='\necho "$s"'
    elif t=='Zig':pre=f'const std=@import("std");\npub fn main() void {{\n const a=[_]i32{{{",".join(map(str,a))}}};\n const n=a.len;\n var s:i32={initial};';post='\n std.debug.print("{d}", .{s});\n}'
    else:pre=f'// Solidity 0.8+\nfunction solve() public pure returns (int256) {{\n int256[{n}] memory a = [int256({a[0]}),{",".join(map(str,a[1:]))}];\n uint n=a.length;\n int256 s={initial};';post='\n return s;\n}'
    # use logical zero-based indices throughout, translating Lua index expressions.
    def exp(v):
     if t=='Lua':v=re.sub(r'a\[([^\]]+)\]',r'a[(\1)+1]',v).replace('!=','~=').replace('&&','and').replace('||','or')
     if t=='Go':v=v.replace('&&','&&')
     if t=='Solidity':v=v.replace('n', 'int256(n)') if v=='n' else v
     if t=='Zig' and v=='n':v='@as(i32,@intCast(n))'
     return v
    def stmt(x,ind=2):
     z=' '*ind;typ,*v=x
     if typ in ('set','add'):
      e=exp(v[0]);e=f's+({e})' if typ=='add' else e
      return z+(f'((s={e}))' if t=='Bash' else f's={e}'+(';' if t in ['C','Zig','Solidity'] else ''))
     if typ=='if':
      test=exp(v[0]);b='\n'.join(stmt(y,ind+2) for y in v[1])
      if t=='Lua':return f'{z}if {test} then\n{b}\n{z}end'
      if t=='Bash':return f'{z}if (({test})); then\n{b}\n{z}fi'
      if t=='Go':return f'{z}if {test} {{\n{b}\n{z}}}'
      return f'{z}if ({test}) {{\n{b}\n{z}}}'
     if typ=='loop':
      var,start,end,sub=v;b='\n'.join(stmt(y,ind+2) for y in sub)
      if t=='Lua':return f'{z}for {var}={start},({end})-1 do\n{b}\n{z}end'
      if t=='Bash':return f'{z}for (({var}={start}; {var}<{end}; {var}++)); do\n{b}\n{z}done'
      if t=='Go':return f'{z}for {var}:={start}; {var}<{end}; {var}++ {{\n{b}\n{z}}}'
      if t=='Zig':return f'{z}for ({start}..{end}) |{var}| {{\n{b}\n{z}}}'
      return f'{z}for ({"uint" if t=="Solidity" else "int"} {var}={start}; {var}<{end}; {var}++) {{\n{b}\n{z}}}'
    code=pre+'\n'+'\n'.join(stmt(x) for x in body)+post
    if t=='Go' and 'n' not in '\n'.join(stmt(x) for x in body):code=code.replace(' n:=len(a);','')
    # Zig errors on unused local constants; avoid n/a where not referenced.
    if t=='Zig':
     b='\n'.join(stmt(x) for x in body)
     if not re.search(r'\bn\b',b):code=code.replace(' const n=a.len;\n','')
     if not re.search(r'\ba\b',b) and 'a.len' not in code:code=re.sub(r' const a=.*?;\n','',code)
    # Go compiler requires a be used even for a length-only exercise (len(a) uses a).
    if t=='Go' and 'n:=len(a)' not in code and not re.search(r'\ba\[',code):code=code.replace('a:=','_ = ')
    add(t,l,c,code,answer,[n,a[0],a[-1],sum(a),p,k],kind='return' if t=='Solidity' else 'output')
   loop=lambda sub,start='0',end='n':('loop','i',start,end,sub)
   cond=lambda test,*sub:('if',test,list(sub))
   S=lambda x:('set',x)
   A=lambda x:('add',x)
   # First three require no loop. A varied sequence length and item positions makes results non-repeated.
   for c,v,ans in [('array-index',f'a[{k}]',a[k]),('array-length','n',n),('last-element','a[n-1]',a[-1]),('operator-precedence',f'a[0]+a[{k}]*{p}',a[0]+a[k]*p)]:
    render(c,'easy',0,[S(v)],ans)
   render('accumulation','easy',0,[loop([A('a[i]')])],sum(a))
   render('conditional','easy',0,[cond('a[0]>a[1]',S('a[0]')),cond('a[0]<=a[1]',S('a[1]'))],max(a[:2]))
   render('update','easy',0,[S('a[0]'),A(f'a[{k}]')],a[0]+a[k])
   render('modulo','easy',0,[S(f'a[{k}]%{p}')],a[k]%p)
   for c,sub,ans,init in [
    ('count-even',[cond('a[i]%2==0',A('1'))],sum(v%2==0 for v in a),0),
    ('conditional-sum',[cond(f'a[i]>{p}',A('a[i]'))],sum(v for v in a if v>p),0),
    ('min',[cond('a[i]<s',S('a[i]'))],min(a),max(a)+1),
    ('max',[cond('a[i]>s',S('a[i]'))],max(a),0),
    ('square-sum',[A('a[i]*a[i]')],sum(v*v for v in a),0),
    ('transform',[A(f'a[i]*{p}+1')],sum(v*p+1 for v in a),0),
    ('count-matches',[cond(f'a[i]=={a[k]}',A('1'))],a.count(a[k]),0),
    ('divisibility',[cond(f'a[i]%{p}==0',A('a[i]'))],sum(v for v in a if v%p==0),0)]:
    render(c,'medium',init,[loop(sub)],ans)
   # Paired conditions / nested control flow / indexing.
   render('inversions','hard',0,[loop([('loop','j','i+1','n',[cond('a[i]>a[j]',A('1'))])])],sum(a[i]>a[q] for i in range(n) for q in range(i+1,n)))
   render('adjacent-increases','hard',0,[loop([cond('a[i]>a[i-1]',A('1'))],start='1')],sum(a[i]>a[i-1] for i in range(1,n)))
   render('nested-condition','hard',0,[loop([cond(f'a[i]>{p}',cond('a[i]%2==0',A('a[i]*a[i]')))])],sum(v*v for v in a if v>p and v%2==0))
   render('pair-sum','hard',0,[loop([('loop','j','i+1','n',[cond(f'a[i]+a[j]>{p*3}',A('1'))])])],sum(a[i]+a[q]>p*3 for i in range(n) for q in range(i+1,n)))
   render('suffix-transform','hard',0,[loop([cond('a[i]%2!=0',A(f'a[i]*{p}'))],start=str(k))],sum(v*p for v in a[k:] if v%2))
   render('alternating-fold','hard',0,[loop([cond('i%2==0',A('a[i]')),cond('i%2!=0',A('-a[i]'))])],sum(v if i%2==0 else -v for i,v in enumerate(a)))
   render('conditional-index','hard',0,[loop([cond('i%2==0',cond(f'a[i]>={p}',A('a[i]')))])],sum(v for i,v in enumerate(a) if i%2==0 and v>=p))
   render('stateful-fold','hard',0,[loop([cond('a[i]>s',S('a[i]')),cond('a[i]<s',A('1'))])],__import__('functools').reduce(lambda s,v:max(s,v)+(v<max(s,v)),a,0))
imperative()
# Assembly (x86-32 Intel syntax). Trace actual register operations; no system calls.
def asm():
 for j in range(14):
  a=10+j*3;b=(a+2 if j%3==0 else 2+j%7);c=1+j%4;d=4+j%5
  easy=[('mov',f'mov eax, {a}\nmov ebx, {b}\nmov eax, ebx',b),
  ('add',f'mov eax, {a}\nadd eax, {b}',a+b),('sub',f'mov eax, {a}\nsub eax, {b}',(a-b)&0xffffffff),
  ('inc-dec',f'mov eax, {a}\ninc eax\ninc eax\ndec eax',a+1),
  ('imul',f'mov eax, {a}\nimul eax, {b}',a*b),('and',f'mov eax, {a}\nand eax, {b}',a&b),
  ('or',f'mov eax, {a}\nor eax, {b}',a|b),('xor',f'mov eax, {a}\nxor eax, {b}',a^b)]
  med=[('shift-left',f'mov eax, {a}\nshl eax, {c}',a<<c),('shift-right',f'mov eax, {a}\nshr eax, {c}',a>>c),
  ('addressing',f'mov ebx, {a}\nmov ecx, {b}\nlea eax, [ebx + ecx*4 + {d}]',a+b*4+d),
  ('division',f'mov eax, {a}\nxor edx, edx\nmov ebx, {b}\ndiv ebx',a//b),
  ('remainder',f'mov eax, {a}\nxor edx, edx\nmov ebx, {b}\ndiv ebx\nmov eax, edx',a%b),
  ('exchange',f'mov eax, {a}\nmov ebx, {b}\nxchg eax, ebx\nadd eax, ebx',a+b),
  ('comparison',f'mov eax, {a}\ncmp eax, {b}\nseta al\nmovzx eax, al',int(a>b)),
  ('loop',f'mov ecx, {b}\nmov eax, {a}\nagain:\nadd eax, {d}\nloop again',a+b*d)]
  hard=[('carry',f'mov eax, 0xffffffff\nadd eax, {b}\nadc eax, {a}',b-1+a+1),
  ('signed-branch',f'mov eax, -{a}\ncmp eax, -{b}\njl less\nmov eax, {d}\njmp done\nless:\nmov eax, {c}\ndone:',c if -a<-b else d),
  ('mask-composition',f'mov eax, {a}\nshl eax, {c}\nxor eax, {b}\nand eax, 255',((a<<c)^b)&255),
  ('partial-register',f'mov eax, {a*256}\nmov al, {b}\nadd eax, {d}',a*256+b+d),
  ('stack',f'mov eax, {a}\npush eax\nmov eax, {b}\npush eax\npop ebx\npop eax\nimul eax, ebx',a*b),
  ('accumulating-loop',f'mov eax, {a}\nmov ecx, {b}\nagain:\nadd eax, ecx\nloop again',a+b*(b+1)//2),
  ('conditional-move',f'mov eax, {a}\nmov ebx, {b}\ncmp eax, ebx\ncmova eax, ebx\nadd eax, {d}',min(a,b)+d),
  ('bit-test',f'mov eax, {a}\nbt eax, {c}\nsetc al\nmovzx eax, al', (a>>c)&1)]
  for l,items in [('easy',easy),('medium',med),('hard',hard)]:
   for c_,s,v in items:add('Assembly',l,c_,'; x86-32 (Intel syntax)\n'+s,v,[a,b,c,d],kind='eax')
asm()
# SQLite: execute original SQL queries to derive each correct answer.
import sqlite3
def sql():
 with sqlite3.connect(':memory:') as db:
  for j in range(14):
   a=2+j;b=3+j%5;c=5+j%4
   base=f'WITH t(id, grp, v) AS (VALUES (1,1,{a}),(2,1,{b}),(3,2,{c}),(4,2,{a+3}),(5,3,NULL)) '
   E=[('select',f'SELECT v FROM t WHERE id={1+j%4}'),('count','SELECT COUNT(*) FROM t'),('count-null','SELECT COUNT(v) FROM t'),('sum','SELECT SUM(v) FROM t'),('min','SELECT MIN(v) FROM t'),('max','SELECT MAX(v) FROM t'),('comparison',f'SELECT COUNT(*) FROM t WHERE v>{b}'),('null','SELECT COALESCE(v, '+str(a)+') FROM t WHERE id=5')]
   M=[('grouping',f'SELECT SUM(v) FROM t WHERE grp={1+j%2} GROUP BY grp'),('distinct','SELECT COUNT(DISTINCT v) FROM t'),('ordering',f'SELECT v FROM t WHERE v IS NOT NULL ORDER BY v DESC LIMIT 1 OFFSET {j%4}'),('case',f'SELECT SUM(CASE WHEN v>{b} THEN v ELSE 0 END) FROM t'),('subquery','SELECT COUNT(*) FROM t WHERE v>(SELECT AVG(v) FROM t)'),('having',f'SELECT COUNT(*) FROM (SELECT grp FROM t GROUP BY grp HAVING SUM(v)>{a})'),('self-join','SELECT COUNT(*) FROM t a JOIN t b ON a.grp=b.grp AND a.id<b.id'),('union','SELECT COUNT(*) FROM (SELECT v FROM t WHERE grp=1 UNION SELECT v FROM t WHERE grp=2)')]
   H=[('window-rank',f'SELECT r FROM (SELECT id,DENSE_RANK() OVER(ORDER BY v DESC) AS r FROM t WHERE v IS NOT NULL) WHERE id={1+j%4}'),('window-running',f'SELECT s FROM (SELECT id,SUM(v) OVER(ORDER BY id) s FROM t) WHERE id={1+j%4}'),('partition-window',f'SELECT s FROM (SELECT id,SUM(v) OVER(PARTITION BY grp) s FROM t) WHERE id={1+j%4}'),('correlated','SELECT COUNT(*) FROM t a WHERE v>(SELECT AVG(v) FROM t b WHERE a.grp=b.grp)'),('anti-join',f'SELECT COUNT(*) FROM t a WHERE NOT EXISTS(SELECT 1 FROM t b WHERE b.grp=a.grp AND b.v>{c})'),('recursive-cte',f'SELECT SUM(x) FROM (WITH RECURSIVE r(x) AS (SELECT {a} UNION ALL SELECT x+1 FROM r WHERE x<{a+c}) SELECT * FROM r)'),('conditional-aggregate',f'SELECT SUM(CASE WHEN grp=1 THEN v ELSE -COALESCE(v,0) END) FROM t'),('left-join',f'SELECT COUNT(b.id) FROM t a LEFT JOIN t b ON a.grp=b.grp AND b.v>{b} WHERE a.id={1+j%4}')]
   for l,items in [('easy',E),('medium',M),('hard',H)]:
    for cc,q in items:
     code=base+q+';'; v=db.execute(code).fetchone()[0]
     assert isinstance(v,int),(code,v)
     add('SQL',l,cc,code,v,[a,b,c,a+b],kind='result');BANK['SQL'][l][-1]['verified']=True
sql()
# Localized prompts for markup/style questions. The code and answers retain standard HTML/CSS syntax.
PROMPTS={
'visible':['Which text appears inside the rendered element?','Ի՞նչ տեքստ է երևում ցուցադրված տարրի ներսում։','Qual texto aparece no elemento renderizado?','¿Qué texto aparece dentro del elemento renderizado?','Quel texte apparaît dans l’élément affiché ?','Какой текст виден в отображённом элементе?','Welcher Text erscheint im gerenderten Element?','Jaký text se zobrazí v prvku?','渲染后的元素中显示什么文本？'],
'href':['Which URL does the link target?','Ո՞ր URL հասցեին է տանում հղումը։','Qual URL é o destino do link?','¿A qué URL apunta el enlace?','Vers quelle URL pointe le lien ?','На какой URL указывает ссылка?','Auf welche URL verweist der Link?','Na jakou URL odkaz směřuje?','链接指向哪个 URL？'],
'alt':['What is the alternative text of the image?','Ո՞րն է նկարի այլընտրանքային տեքստը։','Qual é o texto alternativo da imagem?','¿Cuál es el texto alternativo de la imagen?','Quel est le texte alternatif de l’image ?','Каков альтернативный текст изображения?','Wie lautet der Alternativtext des Bildes?','Jaký je alternativní text obrázku?','图像的替代文本是什么？'],
'field':['What value is submitted for the form field named answer (without user edits)?','Առանց օգտատիրոջ փոփոխության՝ ի՞նչ արժեք կուղարկվի answer անունով դաշտից։','Qual valor será enviado no campo answer sem edição?','¿Qué valor se envía en el campo answer sin editar?','Quelle valeur est envoyée pour le champ answer sans modification ?','Какое значение отправится для поля answer без изменений?','Welcher Wert wird ohne Bearbeitung für answer übermittelt?','Jaká hodnota pole answer se odešle bez úprav?','未编辑时，answer 字段提交什么值？'],
'checked':['How many controls are initially checked?','Քանի՞ կառավարման տարր է սկզբում նշված։','Quantos controles estão inicialmente marcados?','¿Cuántos controles están marcados inicialmente?','Combien de contrôles sont cochés au départ ?','Сколько элементов изначально отмечено?','Wie viele Steuerelemente sind anfangs ausgewählt?','Kolik ovládacích prvků je zpočátku zaškrtnuto?','最初有多少个控件被选中？'],
'cells':['How many table cells are explicitly defined?','Աղյուսակի քանի՞ բջիջ է բացահայտ սահմանված։','Quantas células da tabela são definidas explicitamente?','¿Cuántas celdas se definen explícitamente?','Combien de cellules sont définies explicitement ?','Сколько ячеек таблицы явно определено?','Wie viele Tabellenzellen sind explizit definiert?','Kolik buněk tabulky je výslovně definováno?','显式定义了多少个表格单元格？'],
'options':['How many selectable options does the select element contain (excluding disabled options)?','Քանի՞ ընտրելի տարբերակ կա select տարրում՝ առանց անջատված տարբերակների։','Quantas opções selecionáveis há no select, excluindo as desativadas?','¿Cuántas opciones seleccionables tiene select, sin las desactivadas?','Combien d’options sélectionnables contient select, hors options désactivées ?','Сколько доступных вариантов в select, без отключённых?','Wie viele auswählbare Optionen enthält select, ohne deaktivierte?','Kolik dostupných možností obsahuje select bez zakázaných?','select 中有多少个可选项（不含禁用项）？'],
'list':['How many list items are visible (excluding hidden items)?','Ցանկի քանի՞ տարր է տեսանելի՝ առանց թաքցվածների։','Quantos itens da lista estão visíveis, sem os ocultos?','¿Cuántos elementos de lista son visibles, sin los ocultos?','Combien d’éléments de liste sont visibles, hors éléments masqués ?','Сколько видимых пунктов списка, без скрытых?','Wie viele Listeneinträge sind sichtbar, ohne ausgeblendete?','Kolik položek seznamu je viditelných bez skrytých?','有多少个可见列表项（不含隐藏项）？'],
'method':['Which HTTP method does the form specify?','Ի՞նչ HTTP մեթոդ է սահմանում ձևը։','Qual método HTTP o formulário especifica?','¿Qué método HTTP especifica el formulario?','Quelle méthode HTTP le formulaire spécifie-t-il ?','Какой метод HTTP указан в форме?','Welche HTTP-Methode legt das Formular fest?','Jakou metodu HTTP určuje formulář?','表单指定哪种 HTTP 方法？'],
'columns':['How many columns does this table row occupy, including colspan?','Աղյուսակի այս տողը քանի՞ սյունակ է զբաղեցնում՝ հաշվի առնելով colspan-ը։','Quantas colunas ocupa esta linha, incluindo colspan?','¿Cuántas columnas ocupa esta fila, incluido colspan?','Combien de colonnes cette ligne occupe-t-elle, colspan compris ?','Сколько столбцов занимает строка с учётом colspan?','Wie viele Spalten belegt diese Zeile einschließlich colspan?','Kolik sloupců zabírá řádek včetně colspan?','此行占用多少列（计入 colspan）？'],
'labels':['Which text labels the input with id answer?','Ո՞ր տեքստն է պիտակավորում answer id-ով դաշտը։','Qual texto rotula o campo com id answer?','¿Qué texto etiqueta el campo con id answer?','Quel texte étiquette le champ d’id answer ?','Какой текст подписывает поле с id answer?','Welcher Text beschriftet das Feld mit id answer?','Jaký text označuje pole s id answer?','哪个文本标记 id 为 answer 的输入框？'],
'width':['What is the outer width of #target in CSS pixels (including padding and border, excluding margin)?','Որքա՞ն է #target-ի արտաքին լայնությունը CSS պիքսելներով՝ padding և border ներառյալ, առանց margin-ի։','Qual é a largura externa de #target em pixels CSS, incluindo padding e borda, sem margem?','¿Cuál es el ancho exterior de #target en píxeles CSS, con padding y borde, sin margen?','Quelle est la largeur extérieure de #target en pixels CSS, avec padding et bordure, sans marge ?','Какова внешняя ширина #target в CSS-пикселях, включая padding и границу, без margin?','Wie breit ist #target außen in CSS-Pixeln, mit Padding und Rahmen, ohne Margin?','Jaká je vnější šířka #target v CSS pixelech včetně padding a okraje, bez margin?','#target 的外部宽度是多少 CSS 像素（含内边距和边框，不含外边距）？'],
'fontsize':['What is the computed font-size of #target in CSS pixels?','Որքա՞ն է #target-ի հաշվարկված font-size-ը CSS պիքսելներով։','Qual é o font-size calculado de #target em pixels CSS?','¿Cuál es el font-size calculado de #target en píxeles CSS?','Quelle est la taille de police calculée de #target en pixels CSS ?','Каков вычисленный font-size #target в CSS-пикселях?','Wie groß ist die berechnete Schriftgröße von #target in CSS-Pixeln?','Jaký je vypočtený font-size #target v CSS pixelech?','#target 的计算字体大小是多少 CSS 像素？'],
'color':['Which color is applied to #target?','Ի՞նչ գույն է կիրառվում #target-ի վրա։','Qual cor é aplicada a #target?','¿Qué color se aplica a #target?','Quelle couleur est appliquée à #target ?','Какой цвет применяется к #target?','Welche Farbe erhält #target?','Jaká barva se použije na #target?','#target 使用哪种颜色？'],
'grid':['What is the width of the first grid track in CSS pixels?','Որքա՞ն է grid-ի առաջին սյունակի լայնությունը CSS պիքսելներով։','Qual é a largura da primeira faixa de grid em pixels CSS?','¿Cuál es el ancho de la primera columna grid en píxeles CSS?','Quelle est la largeur de la première piste de grille en pixels CSS ?','Какова ширина первой колонки grid в CSS-пикселях?','Wie breit ist die erste Grid-Spalte in CSS-Pixeln?','Jaká je šířka prvního sloupce grid v CSS pixelech?','第一条网格列轨道的宽度是多少 CSS 像素？'],
'opacity':['What is the computed opacity of #target?','Ո՞րն է #target-ի հաշվարկված opacity արժեքը։','Qual é a opacity calculada de #target?','¿Cuál es la opacity calculada de #target?','Quelle est l’opacité calculée de #target ?','Какова вычисленная opacity #target?','Wie lautet die berechnete Opacity von #target?','Jaká je vypočtená opacity #target?','#target 的计算 opacity 值是什么？'],
'display':['What is the computed display value of #target?','Ո՞րն է #target-ի հաշվարկված display արժեքը։','Qual é o display calculado de #target?','¿Cuál es el display calculado de #target?','Quelle est la valeur display calculée de #target ?','Каково вычисленное значение display #target?','Wie lautet der berechnete display-Wert von #target?','Jaká je vypočtená hodnota display #target?','#target 的计算 display 值是什么？']
}
LANGS=['en','hy','pt','es','fr','ru','de','cs','zh']
def markup(t,l,c,p,code,a,wrong):
 before=len(BANK[t][l]);add(t,l,c,code,a,wrong,kind='markup')
 if len(BANK[t][l])>before:BANK[t][l][-1]['prompts']=dict(zip(LANGS,PROMPTS[p]))
def web():
 colors=['red','blue','green','purple','orange','black','teal','navy','brown','pink','gold','gray','lime','maroon']
 for i in range(14):
  n=i+2; a=f'item-{n}';b=f'entry-{n}';c=f'option-{n}';d=f'value-{n}';wrong=[b,c,d,'none']
  def h(l,co,p,code,ans,opts=()):markup('HTML',l,co,p,code,ans,opts)
  for co,p,code,ans,opts in [
    ('text','visible',f'<p>{a}</p>',a,wrong),('anchor','href',f'<a href="/{a}">{b}</a>','/'+a,['/'+b,'/'+c,'/'+d]),
    ('image-alt','alt',f'<img src="{b}.png" alt="{a}">',a,wrong),
    ('input-value','field',f'<form><input name="answer" value="{a}" placeholder="{b}"></form>',a,wrong),
    ('list','list',f'<ul>'+''.join(f'<li>{a}-{k}</li>' for k in range(n))+'</ul>',n,[]),
    ('checkbox','checked',f'<input type="checkbox" checked>\n'*(n%4+1)+f'<input type="checkbox" value="{a}">',n%4+1,[]),
    ('table','cells','<table><tr>'+''.join(f'<td>{a}-{k}</td>' for k in range(n))+'</tr></table>',n,[]),
    ('select','options','<select>'+''.join(f'<option>{a}-{k}</option>' for k in range(n))+'</select>',n,[])]:
   h('easy',co,p,code,ans,opts)
  medium=[
   ('selected-option','field',f'<form><select name="answer"><option value="{b}">{c}</option><option selected value="{a}">{d}</option></select></form>',a,wrong),
   ('radio','field',f'<form><input type="radio" name="answer" value="{b}"><input type="radio" checked name="answer" value="{a}"></form>',a,wrong),
   ('textarea','field',f'<form><textarea name="answer" placeholder="{b}">{a}</textarea></form>',a,wrong),
   ('label-for','labels',f'<label for="other">{b}</label><input id="other"><label for="answer">{a}</label><input id="answer">',a,wrong),
   ('colspan','columns',f'<table><tr><td colspan="{n}">{a}</td><td>{b}</td></tr></table>',n+1,[]),
   ('hidden-list','list',f'<ul>'+''.join(f'<li {"hidden" if k%2 else ""}>{a}-{k}</li>' for k in range(n))+'</ul>',(n+1)//2,[]),
   ('disabled-option','options',f'<select>'+''.join(f'<option {"disabled" if k%3==0 else ""}>{a}-{k}</option>' for k in range(n))+'</select>',sum(k%3!=0 for k in range(n)),[]),
   ('form-method','method',f'<form action="/{a}" method="post"><input name="answer"></form>','POST',['GET','PUT','DELETE'])]
  hard=[
   ('disabled-control','field',f'<form><input disabled name="answer" value="{b}"><input name="answer" value="{a}"></form>',a,wrong),
   ('unchecked-control','field',f'<form><input type="checkbox" name="answer" value="{b}"><input type="checkbox" name="answer" checked value="{a}"></form>',a,wrong),
   ('form-owner','field',f'<form id="main"><input name="other" value="{b}"></form><input form="main" name="answer" value="{a}">',a,wrong),
   ('disabled-fieldset','field',f'<form><fieldset disabled><input name="answer" value="{b}"></fieldset><input readonly name="answer" value="{a}"></form>',a,wrong),
   ('optgroup','options',f'<select><optgroup disabled label="{b}"><option>{c}</option></optgroup><optgroup label="{a}">'+''.join(f'<option>{d}-{k}</option>' for k in range(n))+'</optgroup></select>',n,[]),
   ('nested-list','list',f'<ul><li>{a}<ul>'+''.join(f'<li>{b}-{k}</li>' for k in range(n))+'</ul></li><li hidden>{d}</li></ul>',n+1,[]),
   ('multiple-colspan','columns',f'<table><tr><td colspan="{n}">{a}</td><td colspan="2">{b}</td><th>{c}</th></tr></table>',n+3,[]),
   ('radio-group','checked',f'<form><input type="radio" name="{a}" checked><input type="radio" name="{a}"><input type="radio" name="{b}" checked>'+('<input type="checkbox" checked>'*(n%4+1))+'</form>',n%4+3,[])]
  for l,items in [('medium',medium),('hard',hard)]:
   for co,p,code,ans,opts in items:h(l,co,p,code,ans,opts)
  # CSS explicit fixtures avoid unstated browser defaults.
  w=100+10*i;p=2+i;b=1+i%4;f=12+i;u=colors[i];v=colors[(i+1)%14];z=colors[(i+2)%14];ww=colors[(i+3)%14]
  def css(l,co,pr,style,ans,opts=(),html='<div id="target">Text</div>'):
   markup('CSS',l,co,pr,'<style>\n'+style+'\n</style>\n'+html,ans,opts)
  col=[v,z,ww];disp=['block','inline','flex','grid']
  css('easy','width','width',f'#target {{ width:{w}px; padding:0; border:0; }}',w)
  css('easy','content-box','width',f'#target {{ box-sizing:content-box; width:{w}px; padding:{p}px; border:{b}px solid; }}',w+2*p+2*b)
  css('easy','border-box','width',f'#target {{ box-sizing:border-box; width:{w}px; padding:{p}px; border:{b}px solid; }}',w)
  css('easy','font-size','fontsize',f'#target {{ font-size:{f}px; }}',f)
  css('easy','color','color',f'#target {{ color:{u}; }}',u,col)
  css('easy','display','display',f'#target {{ display:{disp[i%4]}; }} .other{i} {{ color:red; }}',disp[i%4],['block','inline','flex','grid','none'])
  css('easy','cascade','color',f'#target {{ color:{v}; }} #target {{ color:{u}; }}',u,col)
  css('easy','opacity','opacity',f'#target {{ opacity:{(i%9+1)/10}; width:{w}px; }}',str((i%9+1)/10),['0','1','0.05','0.95'])
  html='<div class="parent"><div id="target" class="child">Text</div></div>'
  css('medium','percent-width','width',f'.parent {{ width:{w*2}px; }} #target {{ width:50%; padding:0; border:0; }}',w,html=html)
  css('medium','inheritance','fontsize',f'.parent {{font-size:{f}px}} #target {{font-size:2em}}',f*2,html=html)
  css('medium','specificity','color',f'#target {{color:{u}}} .parent .child {{color:{v}}}',u,col,html)
  css('medium','class-override','color',f'div {{color:{v}}} .child {{color:{u}}}',u,col,html)
  css('medium','box-asymmetry','width',f'#target {{width:{w}px; box-sizing:content-box; padding-left:{p}px; padding-right:{b}px; border-left:2px solid; border-right:3px solid; }}',w+p+b+5)
  css('medium','max-width','width',f'#target {{width:{w+40}px; max-width:{w}px; padding:0; border:0; }}',w)
  css('medium','grid-fraction','grid',f'#target {{display:grid; width:{w*3}px; grid-template-columns:1fr 2fr; gap:0; }}',w,html='<div id="target"><div></div><div></div></div>')
  css('medium','custom-property','color',f'.parent {{ --theme:{u}; }} #target {{ color:var(--theme,{v}); }}',u,col,html)
  css('hard','important','color',f'#target {{color:{v}}} .child {{color:{u} !important}}',u,col,html)
  css('hard','custom-fallback','color',f'#target {{ color:var(--unset, var(--local,{u})); }} .other{i} {{color:{v}}}',u,col)
  css('hard','min-max','width',f'#target {{width:{w-30}px; min-width:{w}px; max-width:{w+10}px; padding:0; border:0; }}',w)
  css('hard','calc-width','width',f'.parent {{width:{w*2}px;}} #target {{width:calc(50% - {p}px); padding:0; border:0;}}',w-p,html=html)
  css('hard','grid-gap','grid',f'#target {{display:grid; width:{w*3+p}px; gap:{p}px; grid-template-columns:1fr 2fr}}',w,html='<div id="target"><div></div><div></div></div>')
  css('hard','specificity-where','color',f':where(#target) {{color:{v}}} .child {{color:{u}}}',u,col,html)
  css('hard','nested-em','fontsize',f'.parent {{font-size:{f*2}px;}} #target {{font-size:.5em;}}',f,html=html)
  css('hard','layer-order','color',f'@layer first, second; @layer first {{ #target {{color:{v}}} }} @layer second {{ div {{color:{u}}} }}',u,col)
web()
# TypeScript compile-time types (strict mode), separate from JavaScript runtime tasks.
TYPE_PROMPT=dict(zip(LANGS,['What is the TypeScript type of Answer (strict mode)?','Ո՞րն է Answer-ի TypeScript տիպը (strict ռեժիմում)։','Qual é o tipo TypeScript de Answer (modo strict)?','¿Cuál es el tipo TypeScript de Answer (modo strict)?','Quel est le type TypeScript de Answer (mode strict) ?','Какой тип TypeScript у Answer (режим strict)?','Welchen TypeScript-Typ hat Answer (strict-Modus)?','Jaký typ TypeScript má Answer (strict režim)?','Answer 的 TypeScript 类型是什么（strict 模式）？']))
for lev,concept,code,a,wrong in [
 ('easy','primitive-type','let value = 42;\ntype Answer = typeof value;','number',['string','boolean','42']),
 ('easy','literal-type','const value = "hello";\ntype Answer = typeof value;','"hello"',['string','number','any']),
 ('easy','tuple-index','type Pair = [string, number];\ntype Answer = Pair[1];','number',['string','boolean','Pair']),
 ('easy','array-type','let values = [1, 2, 3];\ntype Answer = typeof values;','number[]',['[number]','string[]','number']),
 ('medium','keyof','type User = {name: string; age: number};\ntype Answer = keyof User;','"name" | "age"',['string','string | number','User']),
 ('medium','union-exclude','type Answer = Exclude<"a" | "b" | "c", "b">;','"a" | "c"',['"b"','never','"a" | "b"']),
 ('medium','indexed-access','type Data = {id: number; active: boolean};\ntype Answer = Data["active"];','boolean',['number','Data','string']),
 ('medium','generic-return','function f<T>(x: T): T {return x;}\nlet answer = f<number>(4);\ntype Answer = typeof answer;','number',['T','4','unknown']),
 ('hard','conditional-type','type IsString<T> = T extends string ? true : false;\ntype Answer = IsString<string | number>;','boolean',['true','false','never']),
 ('hard','infer','type Element<T> = T extends (infer U)[] ? U : never;\ntype Answer = Element<string[]>;','string',['string[]','unknown','never']),
 ('hard','mapped-type','type R = {readonly id: number; name?: string};\ntype Answer = Required<R>["name"];','string',['string | undefined','undefined','never']),
 ('hard','returntype','type Answer = ReturnType<() => Promise<number>>;','Promise<number>',['number','Promise<unknown>','void']),
 ('hard','nonnullable','type Answer = NonNullable<string | null | undefined>;','string',['null','undefined','never']),
 ('hard','template-literal','type Answer = `item-${"a" | "b"}`;','"item-a" | "item-b"',['string','"item-a"','never'])]:
 add('TypeScript',lev,concept,code,a,wrong,kind='markup')
 BANK['TypeScript'][lev][-1]['prompts']=TYPE_PROMPT
if __name__=='__main__':
 for t,levels in BANK.items():
  print(t,*(len(v) for v in levels.values()))
  assert all(len(v)>=100 for v in levels.values()),t
 (ROOT/'public'/'programming-expansion.js').write_text('const PROGRAMMING_EXPANSION='+json.dumps(BANK,ensure_ascii=False,separators=(',',':'))+';\n')
