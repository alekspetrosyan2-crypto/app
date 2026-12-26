"""Original language-specific algorithm questions, with deterministic reference answers.
The snippets are never executed by the web app. No learner code is executed.
"""
import json, pathlib, collections
R=pathlib.Path(__file__).resolve().parent
topics=json.loads((R/'topics.json').read_text())[:30]
# Each native dialect: declaration, assignment, branch, counted loop, conditional loop,
# function declaration, call, wrapping. Body placeholders are substituted, not evaluated.
# The result variable is the value in the question; no print required.
D={}
def d(name,decl,assign,both,loop,wh,func,call,wrap='{body}',mod='%',and_='&&',eq='=='):
    D[name]=(decl,assign,both,loop,wh,func,call,wrap,mod,and_,eq)
def cstyle(name,decl,func,wrap,assign='{v} = {e};',loop='for (int i = 1; i <= {n}; ++i) {{\n{body}\n}}',both='if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}',wh='while ({cond}) {{\n{body}\n}}',call='f({arg})'):
    d(name,decl,assign,both,loop,wh,func,call,wrap)
cstyle('C','int {v} = {e};','int f(int x) {{\n{body}\n}}','#include <stdio.h>\n{fn}\nint main(void) {{\n{body}\n}}')
cstyle('C++','int {v} = {e};','int f(int x) {{\n{body}\n}}','{fn}\nint main() {{\n{body}\n}}')
cstyle('C#','int {v} = {e};','int f(int x) {{\n{body}\n}}','{fn}\n{body}')
cstyle('Java','int {v} = {e};','static int f(int x) {{\n{body}\n}}','class Main {{\n{fn}\npublic static void main(String[] args) {{\n{body}\n}}\n}}')
cstyle('JavaScript','let {v} = {e};','function f(x) {{\n{body}\n}}','{fn}\n{body}',loop='for (let i = 1; i <= {n}; i++) {{\n{body}\n}}')
cstyle('TypeScript','let {v}: number = {e};','function f(x: number): number {{\n{body}\n}}','{fn}\n{body}',loop='for (let i = 1; i <= {n}; i++) {{\n{body}\n}}')
cstyle('Dart','int {v} = {e};','int f(int x) {{\n{body}\n}}','{fn}\nvoid main() {{\n{body}\n}}')
cstyle('Solidity','uint {v} = {e};','function f(uint x) internal pure returns (uint) {{\n{body}\n}}','pragma solidity ^0.8.0;\ncontract Lab {{\n{fn}\nfunction run() public pure returns (uint) {{\n{body}\nreturn result;\n}}\n}}',loop='for (uint i = 1; i <= {n}; ++i) {{\n{body}\n}}')
d('Python','{v} = {e}','{v} = {e}','if {cond}:\n{yes}\nelse:\n{no}','for i in range(1, {n} + 1):\n{body}','while {cond}:\n{body}','def f(x):\n{body}','f({arg})','{fn}\n{body}',and_='and')
d('Go','{v} := {e}','{v} = {e}','if {cond} {{\n{yes}\n}} else {{\n{no}\n}}','for i := 1; i <= {n}; i++ {{\n{body}\n}}','for {cond} {{\n{body}\n}}','func f(x int) int {{\n{body}\n}}','f({arg})','package main\n{fn}\nfunc main() {{\n{body}\n_ = result\n}}')
d('Rust','let mut {v}: i32 = {e};','{v} = {e};','if {cond} {{\n{yes}\n}} else {{\n{no}\n}}','for i in 1..={n} {{\n{body}\n}}','while {cond} {{\n{body}\n}}','fn f(x: i32) -> i32 {{\n{body}\n}}','f({arg})','{fn}\nfn main() {{\n{body}\n}}')
d('Swift','var {v} = {e}','{v} = {e}','if {cond} {{\n{yes}\n}} else {{\n{no}\n}}','for i in 1...{n} {{\n{body}\n}}','while {cond} {{\n{body}\n}}','func f(_ x: Int) -> Int {{\n{body}\n}}','f({arg})','{fn}\n{body}')
d('Kotlin','var {v} = {e}','{v} = {e}','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','for (i in 1..{n}) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','fun f(x: Int): Int {{\n{body}\n}}','f({arg})','{fn}\nfun main() {{\n{body}\n}}')
d('PHP','${v} = {e};','${v} = {e};','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','for ($i = 1; $i <= {n}; $i++) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','function f($x) {{\n{body}\n}}','f({arg})','<?php\n{fn}\n{body}')
d('Perl','my ${v} = {e};','${v} = {e};','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','for my $i (1..{n}) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','sub f {{\nmy ($x) = @_;\n{body}\n}}','f({arg})','use strict;\nuse warnings;\n{fn}\n{body}')
d('Ruby','{v} = {e}','{v} = {e}','if {cond}\n{yes}\nelse\n{no}\nend','(1..{n}).each do |i|\n{body}\nend','while {cond} do\n{body}\nend','def f(x)\n{body}\nend','f({arg})','{fn}\n{body}')
d('Lua','local {v} = {e}','{v} = {e}','if {cond} then\n{yes}\nelse\n{no}\nend','for i = 1, {n} do\n{body}\nend','while {cond} do\n{body}\nend','local function f(x)\n{body}\nend','f({arg})','{fn}\n{body}',and_='and')
d('R','{v} <- {e}','{v} <- {e}','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','for (i in seq_len({n})) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','f <- function(x) {{\n{body}\n}}','f({arg})','{fn}\n{body}',mod='%%')
d('Scala','var {v} = {e}','{v} = {e}','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','for (i <- 1 to {n}) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','def f(x: Int): Int = {{\n{body}\n}}','f({arg})','object Main extends App {{\n{fn}\n{body}\n}}')
d('Julia','{v} = {e}','{v} = {e}','if {cond}\n{yes}\nelse\n{no}\nend','for i in 1:{n}\n{body}\nend','while {cond}\n{body}\nend','function f(x)\n{body}\nend','f({arg})','{fn}\nfunction run()\n{body}\nreturn result\nend')
d('MATLAB','{v} = {e};','{v} = {e};','if {cond}\n{yes}\nelse\n{no}\nend','for i = 1:{n}\n{body}\nend','while {cond}\n{body}\nend','function y = f(x)\n{body}\nend','f({arg})','{body}\n{fn}')
d('PowerShell','${v} = {e}','${v} = {e}','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','for ($i = 1; $i -le {n}; $i++) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','function f($x) {{\n{body}\n}}','(f {arg})','{fn}\n{body}',and_='-and',eq='-eq')
d('Zig','var {v}: i32 = {e};','{v} = {e};','if ({cond}) {{\n{yes}\n}} else {{\n{no}\n}}','var i: i32 = 1;\nwhile (i <= {n}) : (i += 1) {{\n{body}\n}}','while ({cond}) {{\n{body}\n}}','fn f(x: i32) i32 {{\n{body}\n}}','f({arg})','{fn}\npub fn main() void {{\n{body}\n}}',and_='and')
# Bash uses arithmetic contexts and function output only for numeric return values.
D['Bash']=None; D['Haskell']=None; D['Elixir']=None

PROMPTS={
'en':['What is the final value of result?','Which expression fills ____ so result equals {a}?','What does the code return?'],
'hy':['Ո՞րն է result փոփոխականի վերջնական արժեքը։','Ո՞ր արտահայտությունը լրացնի ____ հատվածը, որպեսզի result = {a}։','Ի՞նչ արժեք է վերադարձնում կոդը։'],
'ru':['Чему равно итоговое значение result?','Какое выражение заполнит ____, чтобы result = {a}?','Что возвращает код?'],
'pt':['Qual é o valor final de result?','Qual expressão completa ____ para que result = {a}?','O que o código retorna?'],
'es':['¿Cuál es el valor final de result?','¿Qué expresión completa ____ para que result = {a}?','¿Qué devuelve el código?'],
'fr':['Quelle est la valeur finale de result ?','Quelle expression complète ____ pour que result = {a} ?','Que renvoie ce code ?'],
'de':['Was ist der Endwert von result?','Welcher Ausdruck ergänzt ____, sodass result = {a}?','Was gibt der Code zurück?'],
'cs':['Jaká je konečná hodnota result?','Který výraz doplní ____, aby result = {a}?','Co kód vrátí?'],
'zh':['result 的最终值是多少？','哪个表达式填入 ____ 后 result = {a}？','这段代码返回什么？']}
BANK={t:{l:[] for l in ('easy','medium','hard')} for t in topics}
def numeric_options(a):
    opts=[a,a+1,a-1 if a>0 else a+2,a+3];return list(map(str,opts))
def add(t,level,concept,code,a,kind=0,opts=None,prompt=None,solution=None):
    a=str(a)
    ps={l:(prompt[l] if prompt else p[kind].format(a=a)) for l,p in PROMPTS.items()}
    options=opts or numeric_options(int(a))
    assert len(set(options))==4 and a in options,(t,concept,options,a)
    row=dict(topic=t,level=level,concept=concept,kind='result',code=code.strip(),a=a,options=options,prompts=ps,source='CodeAndOS · original control flow',variant=True,skillCore=True)
    if solution: row['solution']=solution.strip()
    BANK[t][level].append(row)
def indent(s):return '\n'.join('    '+x for x in s.splitlines())
def native(t,n,k,alg):
    decl,assign,both,loop,wh,func,call,wrap,mod,and_,eq=D[t]
    def expr(s):
        if t in ('PHP','Perl','PowerShell'):
            import re
            s=re.sub(r'\b(result|x|i|j)\b',r'$\1',s)
        if t=='PowerShell':s=s.replace('<=','-le').replace('>=','-ge').replace('<','-lt').replace('>','-gt')
        # translate pseudo "i % 2" for MATLAB and signed Zig
        if t in ('MATLAB','Zig'):
            import re
            s=re.sub(r'(\([^()]+\)|\b[ixj]) % (\d+)',(r'mod(\1, \2)' if t=='MATLAB' else r'@mod(\1, \2)'),s)
        else:s=s.replace('%',mod)
        return s.replace(' == ',f' {eq} ').replace(' && ',f' {and_} ')
    def put(v,e,new=False):
        fmt=decl if new else assign
        if t=='Zig' and new and v=='x':fmt='const {v}: i32 = {e};'
        return fmt.format(v=v,e=expr(e))
    def br(c,y,no):return both.format(cond=expr(c),yes=indent(y),no=indent(no))
    def fr(b,n_=n,var='i'):
        import re
        template=re.sub(r'\bi\b',var,loop)
        return template.format(n=expr(str(n_)),body=indent(b))
    def w(c,b):return wh.format(cond=expr(c),body=indent(b))
    def ret(e):
        if t=='MATLAB':return 'y = '+expr(e)+';\nreturn;'
        if t=='R':return 'return('+expr(e)+')'
        return 'return '+expr(e)+(';' if t in ('C','C++','C#','Java','JavaScript','TypeScript','Dart','Solidity','Rust','PHP','Perl','Zig') else '')
    def f(b):
        if t=='Perl':return func.format(body=indent(b))
        return func.format(body=indent(b))
    fn=''
    if alg=='branch':
        body=put('x',str(n),True)+'\n'+put('result','0',True)+'\n'+br(f'x > {k}',put('result','x + 2'),put('result','x * 2'))
        a=n+2 if n>k else n*2
    elif alg=='multi-branch':
        body=put('x',str(n),True)+'\n'+put('result','0',True)+'\n'+br(f'x > {k+2}',put('result','3'),br(f'x >= {k}',put('result','2'),put('result','1')))
        a=3 if n>k+2 else 2 if n>=k else 1
    elif alg=='loop':
        body=put('result','0',True)+'\n'+fr(put('result','result + i'));a=sum(range(1,n+1))
    elif alg=='function':
        fn=f(ret(f'x * 2 + {k}'));body=put('result',call.format(arg=n),True);a=n*2+k
    elif alg=='filter':
        body=put('result','0',True)+'\n'+fr(br('i % 2 == 0',put('result','result + i'),put('result','result + 1')));a=sum(i if i%2==0 else 1 for i in range(1,n+1))
    elif alg=='while':
        body=put('i',str(n),True)+'\n'+put('result','0',True)+'\n'+w('i > 0',put('result','result + i')+'\n'+put('i',f'i - {k}'))
        # Solidity uses unsigned integers: avoid underflow.
        if t=='Solidity':body=put('i',str(n*k),True)+'\n'+put('result','0',True)+'\n'+w('i > 0',put('result','result + i')+'\n'+put('i',f'i - {k}'));a=sum(range(k,n*k+1,k))
        else:a=sum(range(n,0,-k))
    elif alg=='call-branch':
        fn=f(br(f'x % 2 == 0',ret('x + 3'),ret('x * 2')));body=put('result',call.format(arg=n)+' + '+call.format(arg=k),True);a=(n+3 if n%2==0 else n*2)+(k+3 if k%2==0 else k*2)
    elif alg=='state-loop':
        # A loop whose condition and running state both influence future iterations.
        body=put('result','0',True)+'\n'+fr(br('result + i > '+str(k),put('result','result + 1'),put('result','result + i')))
        a=0
        for i in range(1,n+1):a+=1 if a+i>k else i
    elif alg=='nested':
        body=put('result','0',True)+'\n'+fr(fr(br('(i + j) % 2 == 0',put('result','result + i * j'),put('result','result + 1')),k,'j'))
        a=sum(i*j if (i+j)%2==0 else 1 for i in range(1,n+1) for j in range(1,k+1))
    elif alg=='compound':
        body=put('result','0',True)+'\n'+fr(br(f'i % 2 == 0 && i > {k}',put('result','result + i * 2'),put('result','result + 1')));a=sum(2*i if i%2==0 and i>k else 1 for i in range(1,n+1))
    elif alg=='nested-calls':
        fn=f(ret(f'x * 2 + {k}'));body=put('result',call.format(arg=call.format(arg=n)),True);a=(n*2+k)*2+k
    elif alg=='loop-function':
        fn=f(put('result','0',True)+'\n'+fr(br('i % 2 == 0',put('result','result + i'),put('result','result + 1')),'x')+'\n'+ret('result'));body=put('result',call.format(arg=n)+' + '+call.format(arg=k),True);a=sum(sum(i if i%2==0 else 1 for i in range(1,z+1)) for z in (n,k))
    # Zig has strict unused/mutation errors. use const for result if only assigned once,
    # and consume the main variable explicitly. Go variables are used via _ = result.
    if t=='Zig':
        if alg in ('function','call-branch','nested-calls','loop-function'):body=body.replace('var result','const result',1)
        body+='\n_ = result;'
    # Lua cannot have a return followed by statements in same block; both arms return.
    # Language-specific formatting. Omit placeholder function when not needed.
    if t=='MATLAB':code=wrap.format(fn=fn,body=body)
    else:code=wrap.format(fn=fn,body=indent(body) if t in ('C','C++','Java','Go','Rust','Kotlin','Dart','Solidity','Scala','Julia','Zig') else body)
    return code,a
def functional(t,n,k,a):
    if t=='Haskell':
        defs={
        'branch':f'result = if {n} > {k} then {n} + 2 else {n} * 2',
        'loop':f'result = foldl (+) 0 [1..{n}]',
        'function':f'f x = x * 2 + {k}\nresult = f {n}',
        'filter':f'result = sum [if even i then i else 1 | i <- [1..{n}]]',
        'while':f'f x | x <= 0 = 0\n    | otherwise = x + f (x - {k})\nresult = f {n}',
        'call-branch':f'f x = if even x then x + 3 else x * 2\nresult = f {n} + f {k}',
        'compound':f'result = sum [if even i && i > {k} then i * 2 else 1 | i <- [1..{n}]]',
        'nested-calls':f'f x = x * 2 + {k}\nresult = f (f {n})',
        'loop-function':f'f x = sum [if even i then i else 1 | i <- [1..x]]\nresult = f {n} + f {k}'}
    elif t=='Elixir':
        defs={
        'branch':f'result = if {n} > {k}, do: {n} + 2, else: {n} * 2',
        'loop':f'result = Enum.reduce(1..{n}, 0, fn i, acc -> acc + i end)',
        'function':f'f = fn x -> x * 2 + {k} end\nresult = f.({n})',
        'filter':f'result = Enum.reduce(1..{n}, 0, fn i, acc ->\n  acc + if(rem(i, 2) == 0, do: i, else: 1)\nend)',
        'while':f'defmodule Lab do\n  def f(x) when x <= 0, do: 0\n  def f(x), do: x + f(x - {k})\nend\nresult = Lab.f({n})',
        'call-branch':f'f = fn x -> if rem(x, 2) == 0, do: x + 3, else: x * 2 end\nresult = f.({n}) + f.({k})',
        'compound':f'result = Enum.reduce(1..{n}, 0, fn i, acc ->\n  acc + if(rem(i, 2) == 0 and i > {k}, do: i * 2, else: 1)\nend)',
        'nested-calls':f'f = fn x -> x * 2 + {k} end\nresult = f.(f.({n}))',
        'loop-function':f'f = fn x ->\n Enum.reduce(1..x, 0, fn i, acc -> acc + if(rem(i, 2) == 0, do: i, else: 1) end)\nend\nresult = f.({n}) + f.({k})'}
    else:
        defs={
        'branch':f'x={n}\nif (( x > {k} )); then\n  result=$((x + 2))\nelse\n  result=$((x * 2))\nfi',
        'loop':f'result=0\nfor ((i=1; i<={n}; i++)); do\n  ((result += i))\ndone',
        'function':f'f() {{ echo "$(($1 * 2 + {k}))"; }}\nresult=$(f {n})',
        'filter':f'result=0\nfor ((i=1; i<={n}; i++)); do\n  if (( i % 2 == 0 )); then\n    ((result += i))\n  else\n    ((result += 1))\n  fi\ndone',
        'while':f'i={n}\nresult=0\nwhile (( i > 0 )); do\n  ((result += i))\n  ((i -= {k}))\ndone',
        'call-branch':f'f() {{\n  if (( $1 % 2 == 0 )); then echo "$(($1 + 3))";\n  else echo "$(($1 * 2))"; fi\n}}\nresult=$(($(f {n}) + $(f {k})))',
        'compound':f'result=0\nfor ((i=1; i<={n}; i++)); do\n  if (( i % 2 == 0 && i > {k} )); then\n    ((result += i * 2))\n  else\n    ((result += 1))\n  fi\ndone',
        'nested-calls':f'f() {{ echo "$(($1 * 2 + {k}))"; }}\nresult=$(f "$(f {n})")',
        'loop-function':f'f() {{\n  local result=0 i\n  for ((i=1; i<=$1; i++)); do\n    if (( i % 2 == 0 )); then ((result += i)); else ((result += 1)); fi\n  done\n  echo "$result"\n}}\nresult=$(($(f {n}) + $(f {k})))'}
    if a=='multi-branch':
        if t=='Haskell':defs[a]=f'result = if {n} > {k+2} then 3 else if {n} >= {k} then 2 else 1'
        elif t=='Elixir':defs[a]=f'result = cond do\n  {n} > {k+2} -> 3\n  {n} >= {k} -> 2\n  true -> 1\nend'
        else:defs[a]=f'x={n}\nif (( x > {k+2} )); then result=3\nelif (( x >= {k} )); then result=2\nelse result=1\nfi'
    elif a=='state-loop':
        if t=='Haskell':defs[a]=f'result = foldl (\\acc i -> if acc+i > {k} then acc+1 else acc+i) 0 [1..{n}]'
        elif t=='Elixir':defs[a]=f'result = Enum.reduce(1..{n}, 0, fn i, acc -> if acc+i > {k}, do: acc+1, else: acc+i end)'
        else:defs[a]=f'result=0\nfor ((i=1; i<={n}; i++)); do\n  if (( result+i > {k} )); then ((result+=1)); else ((result+=i)); fi\ndone'
    elif a=='nested':
        if t=='Haskell':defs[a]=f'result = sum [if even (i+j) then i*j else 1 | i <- [1..{n}], j <- [1..{k}]]'
        elif t=='Elixir':defs[a]=f'result = Enum.sum(for i <- 1..{n}, j <- 1..{k}, do: if(rem(i+j,2)==0, do: i*j, else: 1))'
        else:defs[a]=f'result=0\nfor ((i=1; i<={n}; i++)); do\n  for ((j=1; j<={k}; j++)); do\n    if (( (i+j)%2==0 )); then ((result+=i*j)); else ((result+=1)); fi\n  done\ndone'
    ref=native('Python',n,k,a)[1]
    return defs[a],ref

ALG={'easy':['branch','loop','function'],'medium':['filter','while','call-branch'],'hard':['compound','nested-calls','loop-function']}
CONCEPT={'branch':'conditions','loop':'counted-loops','function':'functions','filter':'conditional-loops','while':'while-loops','call-branch':'function-conditions','compound':'compound-conditions','nested-calls':'function-composition','loop-function':'function-algorithms'}
for t in D:
    for level,algorithms in ALG.items():
        for alg in algorithms:
            for n,k in [(5,3),(4,6),(7,2),(8,3),(9,4),(6,2),(11,5),(10,4)]:
                code,a=(native(t,n,k,alg) if D[t] else functional(t,n,k,alg))
                # Some values only differ in an unused parameter, dedupe identical code.
                if any(row['code']==code for row in BANK[t][level]):continue
                add(t,level,CONCEPT[alg],code,a)
                # A code completion question on the same algorithm instead of output prediction.
                # Replace the first integer token equal to n (not a substring of another token).
                # Use incremented n options; only accept alternatives whose reference result differs.
                import re
                matches=list(re.finditer(r'(?<![\w.])'+str(n)+r'(?![\w.])',code))
                # For native loop bounds and function arguments, n occurs only once; for if-branches
                # and function nesting, avoid changing several dependent occurrences.
                if alg not in ('loop','filter','compound','function','nested-calls') or len(matches)!=1:continue
                refs=[]
                for delta in (1,2,3,4,5):
                    other,answer=(native(t,n+delta,k,alg) if D[t] else functional(t,n+delta,k,alg))
                    m=matches[0]
                    if other==code[:m.start()]+str(n+delta)+code[m.end():] and answer!=a:refs.append(str(n+delta))
                if len(refs)>=3:
                    m=matches[0];masked=code[:m.start()]+'____'+code[m.end():]
                    prompts={l:p[1].format(a=a) for l,p in PROMPTS.items()}
                    add(t,level,CONCEPT[alg]+'-completion',masked,str(n),opts=[str(n),*refs[:3]],prompt=prompts,solution=code)

# Different control-flow shapes in every general-purpose language.
for t in D:
    for level,alg,concept in [('easy','multi-branch','multiple-branches'),('medium','state-loop','stateful-loops'),('hard','nested','nested-loops')]:
        for n,k in [(3,2),(5,3),(4,5),(7,4)]:
            code,a=native(t,n,k,alg) if D[t] else functional(t,n,k,alg)
            add(t,level,concept,code,a)
# Meaningful operator-completion questions (not just missing numbers).
# For n >= 5, +, -, *, modulo give four different values with operand 2.
for t in D:
    for n,k in [(7,3),(9,4),(11,5)]:
        code,a=(native(t,n,k,'branch') if D[t] else functional(t,n,k,'branch'))
        import re
        if t in ('MATLAB','Zig'):continue # modulo is a function, not an operator
        pattern=r'(\$?x|\b'+str(n)+r') \+ 2'
        m=re.search(pattern,code)
        if not m:continue
        pos=m.start()+m.group().index('+')
        masked=code[:pos]+'____'+code[pos+1:]
        if t=='R':mod='%%'
        elif t=='Haskell':mod='`mod`'
        else:mod='%'
        if t=='Solidity':mod='%'
        if t=='Elixir':continue # rem is a function, not an operator
        add(t,'easy','conditions-completion',masked,'+',opts=['+','-','*',mod],prompt={l:p[1].format(a=a) for l,p in PROMPTS.items()},solution=code)

# SQL: CASE and filtering at easy; conditional aggregation / joins at medium;
# conditional aggregate in grouped subquery and window functions at hard.
for n in range(3,11):
    k=2
    rows=f'WITH t(x) AS (VALUES (1), ({n}), ({n+2}))\n'
    add('SQL','easy','case-condition',f'SELECT CASE WHEN {n} > 5 THEN {n}+1 ELSE {n}*2 END;',n+1 if n>5 else n*2,2)
    add('SQL','easy','where-filter',rows+f'SELECT COUNT(*) FROM t WHERE x >= {n};',2,2)
    add('SQL','medium','conditional-aggregation',rows+f'SELECT SUM(CASE WHEN x >= {n} THEN x ELSE 0 END) FROM t;',2*n+2,2)
    add('SQL','medium','subquery',rows+'SELECT MAX(x) - MIN(x) FROM t;',n+1,2)
    add('SQL','hard','window-function',rows+'SELECT running FROM (SELECT x, SUM(x) OVER (ORDER BY x ROWS UNBOUNDED PRECEDING) AS running FROM t) WHERE x = '+str(n)+';',n+1,2)
    add('SQL','hard','correlated-subquery',rows+'SELECT COUNT(*) FROM t a WHERE EXISTS (SELECT 1 FROM t b WHERE b.x > a.x);',2,2)
# Assembly: NASM Intel x86 syntax, direct branching and count-controlled iterations.
eax={l:p for l,p in {
'en':'What is the final decimal value of EAX?','hy':'Ո՞րն է EAX ռեգիստրի վերջնական տասնորդական արժեքը։','ru':'Каково итоговое десятичное значение EAX?','pt':'Qual é o valor decimal final de EAX?','es':'¿Cuál es el valor decimal final de EAX?','fr':'Quelle est la valeur décimale finale de EAX ?','de':'Was ist der Dezimalwert von EAX am Ende?','cs':'Jaká je konečná desítková hodnota EAX?','zh':'EAX 最终的十进制值是多少？'}.items()}
for n in range(3,11):
    add('Assembly','easy','conditional-jump',f'mov eax, {n}\ncmp eax, 5\njle done\nadd eax, 2\ndone:',n if n<=5 else n+2,prompt=eax)
    add('Assembly','easy','counted-loops',f'xor eax, eax\nmov ecx, {n}\nagain:\n  add eax, 2\n  loop again',2*n,prompt=eax)
    add('Assembly','medium','conditional-loops',f'xor eax, eax\nmov ecx, {n}\nagain:\n  test ecx, 1\n  jnz skip\n  add eax, ecx\nskip:\n  loop again',sum(i for i in range(1,n+1) if i%2==0),prompt=eax)
    add('Assembly','medium','branch-flags',f'mov eax, {n}\ncmp eax, 4\njb small\nshl eax, 1\njmp done\nsmall:\nadd eax, 3\ndone:',n+3 if n<4 else n*2,prompt=eax)
    add('Assembly','hard','nested-loops',f'xor eax, eax\nmov edx, {n}\nouter:\n  mov ecx, 3\ninner:\n  add eax, edx\n  loop inner\n  dec edx\n  jnz outer',3*sum(range(1,n+1)),prompt=eax)
    add('Assembly','hard','function-call',f'jmp start\nf:\n  lea eax, [eax+eax*2]\n  ret\nstart:\n  mov eax, {n}\n  call f\n  call f',9*n,prompt=eax)
# Markup/style do not have imperative if/for statements. Test selectors and DOM/layout semantics.
count_prompt=dict(zip(PROMPTS,['How many elements match the indicated selector?','Քանի՞ տարր է համապատասխանում նշված ընտրիչին։','Сколько элементов соответствует указанному селектору?','Quantos elementos correspondem ao seletor indicado?','¿Cuántos elementos coinciden con el selector indicado?','Combien d’éléments correspondent au sélecteur indiqué ?','Wie viele Elemente passen zum Selektor?','Kolik prvků odpovídá selektoru?','有多少元素匹配指定的选择器？']))
form_prompt=dict(zip(PROMPTS,['How many controls are submitted with this form when submitted normally?','Քանի՞ դաշտի արժեք կուղարկվի այս ձևը սովորական եղանակով ուղարկելիս։','Сколько полей будет отправлено при обычной отправке формы?','Quantos campos são enviados normalmente neste formulário?','¿Cuántos campos se envían normalmente en este formulario?','Combien de champs sont envoyés lors de la soumission normale du formulaire ?','Wie viele Felder werden beim normalen Absenden übertragen?','Kolik polí se odešle při běžném odeslání formuláře?','正常提交此表单时会发送多少个控件？']))
px_prompt=dict(zip(PROMPTS,['What is the total outer width in pixels (excluding margins)?','Որքա՞ն է արտաքին ընդհանուր լայնությունը պիքսելներով (առանց margin-ի)։','Какова общая внешняя ширина в пикселях без margin?','Qual é a largura externa total em pixels (sem margens)?','¿Cuál es el ancho exterior total en píxeles (sin márgenes)?','Quelle est la largeur extérieure totale en pixels (sans marges) ?','Wie groß ist die gesamte Außenbreite in Pixeln (ohne Margin)?','Jaká je celková vnější šířka v pixelech (bez okrajů margin)?','总外部宽度是多少像素（不含外边距）？']))
for n in range(2,10):
    html='<ul>'+''.join(f'<li class="item">{i}</li>' for i in range(n))+'</ul><ul><li>Other</li></ul>'
    add('HTML','easy','document-structure',html+'\n<!-- selector: .item -->',n,prompt=count_prompt)
    html='<form>'+''.join(f'<input name="field{i}" value="{i}">' for i in range(n))+'<input disabled name="skip" value="x"></form>'
    add('HTML','medium','form-submission',html,n,prompt=form_prompt)
    html='<form>'+''.join(f'<input type="checkbox" name="c{i}"'+(' checked' if i%2==0 else '')+'>' for i in range(n))+'<input name="x" disabled></form>'
    add('HTML','hard','successful-controls',html,(n+1)//2,prompt=form_prompt)
    add('CSS','easy','box-model',f'.box {{ box-sizing: content-box; width: {n*20}px; padding: 5px; border: 2px solid black; }}',n*20+14,prompt=px_prompt)
    add('CSS','medium','selector-combinators','<div>'+''.join('<span class="tag">x</span>' if i%2==0 else '<p><span class="tag">y</span></p>' for i in range(n))+'</div>\n/* selector: div > .tag */',(n+1)//2,prompt=count_prompt)
    add('CSS','hard','cascade-box-sizing',f'#card {{ width: {n*20}px; box-sizing: border-box; padding: 8px; border: 2px solid; }}\n.card {{ width: 300px; box-sizing: content-box; }}\n<div id="card" class="card"></div>',n*20,prompt=px_prompt)
# Language-specific data structures, object semantics, type behavior and error handling.
# These questions are distinct from the cross-language control-flow progression.
EXTRA={
'Python':{
'easy':[
('strings','name = "CodeAndOS"\nresult = len(name[:4])',4),
('lists','items = [2, 4, 6]\nitems.append(8)\nresult = items[-1]',8),
('dictionary','scores = {"Ana": 8, "Sam": 5}\nresult = scores.get("Ana", 0)',8),
('boolean','result = int(3 < 4 and 9 == 9)',1)],
'medium':[
('exceptions','try:\n    result = int("abc")\nexcept ValueError:\n    result = 7',7),
('list-mutation','a = [1, 2]\nb = a\nb.append(3)\nresult = len(a)',3),
('dict-aggregation','counts = {}\nfor x in ["a", "b", "a"]:\n    counts[x] = counts.get(x, 0) + 1\nresult = counts["a"]',2),
('parameters','def f(x, step=3):\n    return x + step\nresult = f(2) + f(2, 4)',11)],
'hard':[
('recursion','def f(n):\n    if n <= 1:\n        return 1\n    return n * f(n-1)\nresult = f(5)',120),
('closures','def factory(n):\n    def add(x):\n        return n + x\n    return add\nf = factory(4)\nresult = f(3) + f(5)',16),
('generators','def gen():\n    yield 2\n    yield 5\nit = gen()\nnext(it)\nresult = next(it)',5),
('classes','class Counter:\n    def __init__(self):\n        self.n = 0\n    def add(self, n):\n        self.n += n\nc = Counter()\nc.add(5)\nc.add(2)\nresult = c.n',7),
('exception-finally','result = 0\ntry:\n    result += 2\n    raise ValueError()\nexcept ValueError:\n    result *= 3\nfinally:\n    result += 4',10)]},
'C':{
'easy':[('arrays','int a[] = {2, 5, 8};\nint result = a[1];',5),('integer-division','int result = 17 / 5;',3),('switch','int x = 2, result = 0;\nswitch (x) { case 1: result = 4; break; case 2: result = 7; break; default: result = 9; }',7)],
'medium':[('pointer','int x = 4;\nint *p = &x;\n*p += 3;\nint result = x;',7),('struct','struct Item { int count; };\nstruct Item item = {5};\nitem.count += 2;\nint result = item.count;',7),('pass-by-value','int f(int x) { x += 4; return x; }\n/* inside main */\nint x = 3;\nint result = f(x) + x;',10)],
'hard':[('pointer-arithmetic','int a[] = {10, 20, 30};\nint *p = a + 1;\nint result = *(p + 1) - *p;',10),('recursion','int f(int n) { return n <= 1 ? 1 : n * f(n-1); }\n/* inside main */ int result = f(5);',120),('bitmask','unsigned flags = 0xAu;\nunsigned result = (flags | 1u) & 0xFu;',11)]},
'C++':{
'easy':[('strings','#include <string>\n// inside main\nstd::string s = "Code";\nauto result = s.size();',4),('switch','int x = 2, result = 0;\nswitch (x) { case 2: result = 8; break; default: result = 1; }',8)],
'medium':[('references','int n = 5;\nint& r = n;\nr += 2;\nint result = n;',7),('vectors','#include <vector>\n// inside main\nstd::vector<int> v{1, 2, 3};\nv.pop_back();\nauto result = v.size();',2),('lambda','auto f = [](int x) { return x * x; };\nint result = f(4);',16)],
'hard':[('smart-pointer','#include <memory>\n#include <utility>\n// inside main\nauto p = std::make_unique<int>(7);\nauto q = std::move(p);\nint result = *q;',7),('lambda-capture','int a = 2;\nauto f = [a](int x) { return a+x; };\na = 9;\nint result = f(3);',5),('polymorphism','struct Base { virtual int f() { return 1; } };\nstruct Child : Base { int f() override { return 6; } };\n// inside main\nChild c; Base& b = c;\nint result = b.f();',6)]},
'Rust':{
'easy':[('match','let x = 2;\nlet result = match x { 1 => 4, 2 => 7, _ => 0 };',7),('tuple','let pair = (2, 5);\nlet result = pair.1;',5),('option','let result = Some(4).unwrap_or(0);',4)],
'medium':[('borrowing','let mut n = 3;\nlet r = &mut n;\n*r += 5;\nlet result = n;',8),('result-type','let value: Result<i32, &str> = Err("bad");\nlet result = value.unwrap_or(6);',6),('iterators','let data = [1, 2, 3, 4];\nlet result: i32 = data.iter().filter(|&&x| x % 2 == 0).sum();',6)],
'hard':[('ownership','let a = String::from("rust");\nlet b = a;\nlet result = b.len();',4),('enum','enum State { Ready(i32), Failed }\nlet s = State::Ready(5);\nlet result = match s { State::Ready(x) => x * 2, State::Failed => 0 };',10),('trait','trait Score { fn score(&self) -> i32; }\nstruct Item(i32);\nimpl Score for Item { fn score(&self) -> i32 { self.0 + 2 } }\nlet result = Item(5).score();',7)]},
'JavaScript':{
'easy':[('arrays','const a = [2, 4, 6];\na.push(8);\nconst result = a.length;',4),('boolean','const result = Number(3 < 4 && 7 === 7);',1)],
'medium':[('objects','const item = {count: 4};\nconst other = item;\nother.count += 3;\nconst result = item.count;',7),('exception','let result;\ntry { JSON.parse("{"); } catch (err) { result = 5; }',5)],
'hard':[('closure','function factory(n) { return x => n+x; }\nconst f = factory(4);\nconst result = f(3)+f(5);',16),('async','async function value() { return 5; }\n// inside an async function or ES module\nconst result = (await value()) + 2;',7)]}
}
for topic, levels in EXTRA.items():
    for level, rows in levels.items():
        for concept,code,a in rows:
            # The examples use valid enclosing programs where applicable, not actual runtime execution.
            add(topic,level,concept,code,a)
            BANK[topic][level][-1]['variant']=False

# Extra scenarios in the four core languages; examples go beyond arithmetic/printing.
SCENARIOS = {
'Python': {
'easy': [
('elif','score = 72\nif score >= 90:\n    result = 3\nelif score >= 60:\n    result = 2\nelse:\n    result = 1',2),
('input-validation','password = "abc123"\nif len(password) >= 8:\n    result = 1\nelse:\n    result = 0',0),
('loop-break','result = 0\nfor x in [2, 4, 0, 9]:\n    if x == 0:\n        break\n    result += x',6)],
'medium': [
('continue','result = 0\nfor n in [4, -2, 3, -1, 7]:\n    if n < 0:\n        continue\n    result += n',14),
('log-analysis','logs = ["success", "failed", "failed", "success"]\nresult = 0\nfor entry in logs:\n    if entry == "failed":\n        result += 1',2),
('nested-loop','result = 0\nfor i in range(3):\n    for j in range(i):\n        result += 1',3),
('sets','allowed = {"read", "write"}\nrequested = {"read", "delete"}\nresult = len(allowed & requested)',1),
('unpacking','a, *middle, b = [1, 2, 3, 4, 5]\nresult = sum(middle)',9)],
'hard': [
('algorithm','def first_duplicate(items):\n    seen = set()\n    for item in items:\n        if item in seen:\n            return item\n        seen.add(item)\n    return -1\nresult = first_duplicate([3, 2, 5, 2, 3])',2),
('default-mutation','def f(value, items=None):\n    if items is None:\n        items = []\n    items.append(value)\n    return len(items)\nresult = f(3) + f(4)',2),
('sorting-key','pairs = [(2, 9), (4, 3), (1, 5)]\npairs.sort(key=lambda p: p[1])\nresult = pairs[0][0]',4),
('generator-exhaustion','it = (x*x for x in range(1, 4))\na = sum(it)\nb = sum(it)\nresult = a + b',14),
('binary-search','a = [1, 3, 5, 7, 9]\nlo, hi = 0, len(a) - 1\nresult = -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == 7:\n        result = mid\n        break\n    if a[mid] < 7:\n        lo = mid + 1\n    else:\n        hi = mid - 1',3),
('frequency','items = ["a", "b", "a", "c", "b", "a"]\ncounts = {}\nfor x in items:\n    counts[x] = counts.get(x, 0) + 1\nresult = max(counts.values())',3)]},
'C': {
'easy':[('break','int result=0;\nfor(int i=1;i<=5;i++){\n    if(i==3) break;\n    result+=i;\n}',3)],
'medium':[('continue','int result=0;\nfor(int i=0;i<5;i++){\n    if(i%2==0) continue;\n    result+=i;\n}',4),('array-mutation','int a[]={1,2,3};\nint *p=&a[1];\n*p=8;\nint result=a[0]+a[1];',9)],
'hard':[('pointer-alias','int a=3,b=7;\nint *p=&a,*q=&b;\n*p=*q;\n*q+=2;\nint result=a+b;',16),('nested-loops','int result=0;\nfor(int i=0;i<4;i++){\n    for(int j=0;j<i;j++) result++;\n}',6),('binary-search','int a[]={1,3,5,7,9};\nint lo=0,hi=4,result=-1;\nwhile(lo<=hi){\n    int m=lo+(hi-lo)/2;\n    if(a[m]==7){result=m;break;}\n    if(a[m]<7) lo=m+1;else hi=m-1;\n}',3)]},
'C++':{
'easy':[('break','int result=0;\nfor(int i=1;i<=5;i++){if(i==4) break;result+=i;}',6)],
'medium':[('vector-iteration','std::vector<int> v{1,2,3};\nfor(auto& x : v) x *= 2;\nint result=v[1];',4),('map','std::map<int,int> counts;\ncounts[1]++;counts[2]++;counts[1]++;\nint result=counts[1];',2)],
'hard':[('erase-remove','std::vector<int> v{1,2,2,3};\nv.erase(std::remove(v.begin(),v.end(),2),v.end());\nauto result=v.size();',2),('reference-capture','int n=3;\nauto f=[&n](){ n+=2; return n; };\nf();\nint result=f();',7),('exception','int result=0;\ntry{result=3;throw std::runtime_error("error");}\ncatch(const std::exception&){result+=4;}',7)]},
'Rust':{
'easy':[('if-expression','let x=8;\nlet result=if x%2==0 { x/2 } else { x*2 };',4)],
'medium':[('match-guard','let x=Some(6);\nlet result=match x { Some(n) if n>4 => n+1, Some(n)=>n, None=>0 };',7),('mutable-iterator','let mut data=vec![1,2,3];\nfor x in data.iter_mut(){*x+=2;}\nlet result=data[1];',4)],
'hard':[('result-propagation','fn f(n:i32)->Result<i32, &\'static str>{\n    if n<0 {return Err("negative");}\n    Ok(n*2)\n}\nfn g()->Result<i32,&\'static str>{\n    let x=f(3)?;\n    Ok(x+1)\n}\nlet result=g().unwrap_or(0);',7),('fold','let a=[1,2,3,4];\nlet result=a.iter().fold(0,|acc,&x| if x%2==0 {acc+x*x} else {acc});',20),('pattern-destructure','let data=[Some(3),None,Some(4)];\nlet mut result=0;\nfor item in data {\n    if let Some(n)=item {result+=n;}\n}',7)]}
}
for topic,levels in SCENARIOS.items():
    for level,rows in levels.items():
        for concept,code,a in rows:
            add(topic,level,concept,code,a)
            BANK[topic][level][-1]['variant']=False

assert set(D)|{'SQL','Assembly','HTML','CSS'}==set(topics),(set(topics)-set(D))
for t,levels in BANK.items():
    for level,rows in levels.items():
        assert rows
        assert len({(r['code'],r['prompts']['en']) for r in rows})==len(rows),(t,level)
    print(t,*(len(rows) for rows in levels.values()))
(R/'public/control-flow.js').write_text('const CONTROL_FLOW = '+json.dumps(BANK,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')

# Add new practice exercises alongside the existing catalog, without changing OS/AWS tasks.
skills={t:[] for t in topics}
ext=dict(zip(topics,['py','js','ts','c','cpp','cs','java','go','rs','swift','kt','php','rb','dart','lua','R','scala','pl','sh','ps1','asm','sql','html','css','hs','exs','zig','sol','jl','m']))
for t,levels in BANK.items():
    for level,rows in levels.items():
        # For practice, use only blanks with an explicitly verified target and reference solution.
        for row in rows:
            if not row.get('solution'):continue
            skills[t].append(dict(kind='code',file='exercise.'+ext[t],goal='completion',starter=row['code'],answers=[row['solution']],description=row['prompts'],concept=row['concept'],level=level))
(R/'public/control-flow-practice.js').write_text('const CORE_PRACTICE = '+json.dumps(skills,ensure_ascii=False,separators=(',',':'))+';\nfor(const [t, tasks] of Object.entries(CORE_PRACTICE)) PRACTICE_BANK[t].unshift(...tasks);\n',encoding='utf-8')
