import json,sys
rows=[json.loads(l) for l in open('/tmp/claude-0/s/701532693709/scratchpad/mi2_in/g15.jsonl')]
i=int(sys.argv[1]); s=int(sys.argv[2]); n=int(sys.argv[3])
r=rows[i]
if s==0:
    print('=====', i, r['id'], r['company'], r['date'], '| TITLE:', r['title'], '| ALREADY:', r['already'], '| LEN', len(r['text']))
print('TEXT[%d:%d]:'%(s,s+n), r['text'][s:s+n])
