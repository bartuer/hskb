import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
D='/workspace/m09/tmp/kd1/'
def im(p): return {"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(open(D+p,'rb').read()).decode()}}
q='One small graph: horizontal axis Rx. What is the label of the VERTICAL axis exactly ("I", "1/I", "1/I" written as a fraction, or nothing)? Describe the curve: straight or curved, increasing or decreasing, value at Rx=0. JSON {"vertical_label":"...","curve":"..."}'
for n in 'ABCD':
    for m in ('claude-opus-5-5','gemini-4-neon'):
        r=kv.chat(m,[im(f'h17_fig7_{n}.png'),{"type":"text","text":q}],timeout=600,tries=2); print(n,m,json.dumps(r,ensure_ascii=False)[:300],flush=True)
