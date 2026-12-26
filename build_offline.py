"""Optional, resumable offline-builder for all topics. Uses the configured Gemini API."""
import argparse
import json
import sys
import time
from urllib.error import HTTPError, URLError
import server

def read_bank():
    def load(filename, var):
        raw=(server.PUBLIC/filename).read_text(encoding='utf-8')
        return json.loads(raw.split('const '+var+' = ',1)[1].strip().rstrip(';'))
    original=load('questions.js','BANK')
    fcc=load('offline-github.js','GITHUB_BANK')
    extras=[load('offline-'+name+'.js',var) for name,var in [
        ('aws','AWS_BANK'),('commons','COMMONS_BANK'),('codeprep','CODEPREP_BANK'),
        ('programming','PROGRAMMING_BANK'),('linux','LINUX_BANK')]]+[load('extra-questions.js','EXTRA_BANK')]
    banks={}
    for t in original:
        for l in ('easy','medium','hard'):
            pool=original[t]['levels'][l]+(fcc.get(t,[]) if l=='easy' else [])+[
                q for bank in extras for q in bank.get(t,{}).get(l,[])]
            banks[t,l]={server.question_key(q['q']):q['q'] for q in pool}
    return banks

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--topic',choices=sorted(server.TOPICS)+['all'],default='all')
    parser.add_argument('--level',choices=['easy','medium','hard','all'],default='all')
    parser.add_argument('--lang',choices=server.LANGUAGES,default='en')
    parser.add_argument('--count',type=int,choices=[250,500],default=250)
    parser.add_argument('--max-requests',type=int,default=10)
    parser.add_argument('--delay',type=float,default=12)
    parser.add_argument('--yes',action='store_true',help='Confirm API usage and possible charges.')
    args=parser.parse_args()
    if args.max_requests<1 or args.delay<0:parser.error('Invalid request limit or delay.')
    if not args.yes:
        parser.error('This uses Gemini quota and may cost money. Add --yes only if you accept.')
    server.load_env()
    topics=sorted(server.TOPICS) if args.topic=='all' else [args.topic]
    levels=['easy','medium','hard'] if args.level=='all' else [args.level]
    # Process smallest banks first, so every topic/level receives questions as runs accumulate.
    combinations=[(t,l) for t in topics for l in levels]
    packaged=read_bank()
    requests=0
    while requests<args.max_requests:
        counts=[]
        for topic,level in combinations:
            chosen={'topic':topic,'level':level,'lang':args.lang}
            saved=server.read_saved(chosen)
            texts={**packaged[topic,level],**{server.question_key(q['q']):q['q'] for q in saved}}
            if len(texts)<args.count:
                counts.append((len(texts),topic,level,list(texts.values())))
        if not counts:
            print('All selected offline banks meet the requested count.',flush=True);return
        old,topic,level,saved=min(counts,key=lambda x:(x[0],x[1],x[2]))
        chosen={'topic':topic,'level':level,'lang':args.lang}
        try:
            result=server.cached_or_generate({**chosen,'count':min(10,args.count-old),'exclude':saved})
            requests+=1
            new=len(set(packaged[topic,level]) | {server.question_key(q['q']) for q in server.read_saved(chosen)})
            print(f'{topic} / {level}: {new}/{args.count} available; request {requests}/{args.max_requests}',flush=True)
            if new<=old:
                print('No new questions; stop and retry later.',flush=True);return
        except HTTPError as e:
            print(f'Gemini HTTP {e.code}. Progress saved. Retry later.',file=sys.stderr);return
        except (URLError,TimeoutError,ValueError):
            print('Generation failed. Check key, connection and model. Progress saved.',file=sys.stderr);return
        if requests<args.max_requests:time.sleep(args.delay)
    print('Request limit reached; rerun later to continue. Progress is saved.',flush=True)

if __name__=='__main__':main()
