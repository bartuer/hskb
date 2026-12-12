import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
D='/workspace/m09/tmp/kd1/'
def im(p): return {"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(open(D+p,'rb').read()).decode()}}
Q=open(D+'run/micro.py').read().split('Q="""')[1].split('"""')[0]
for p in ('emb_hdqm21-001.png','emb_hdqm21-002.png','mic600_hd-qm-2021.png'):
    for m in ('claude-opus-5-5','gemini-4-neon','gpt-6.1-sol'):
        r=kv.chat(m,[im(p),{"type":"text","text":"If this image is not a micrometer, say {\"not_micrometer\": true}. "+Q}],timeout=600,tries=2)
        print(p,m,json.dumps(r,ensure_ascii=False)[:400],flush=True)
