import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
D='/workspace/m09/tmp/kd1/'
def im(p): return {"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(open(D+p,'rb').read()).decode()}}
Q="""This is a screw micrometer (螺旋测微器) drawing from an exam (high resolution crop). Read it step by step:
1. Main (fixed) sleeve scale: the last fully visible WHOLE-millimetre line (lines on one side of the datum line, numbered 0,5,10,...): count every line from 0.
2. Is a HALF-millimetre line (on the other side of the datum line) visible past that whole-mm line? yes/no.
3. Thimble (rotating) scale: which thimble division is aligned with the horizontal datum line (estimate one more decimal digit, e.g. 17.3)? List the numbers printed on the thimble near the datum line.
4. Reading = whole + (0.5 if half visible) + thimble*0.01 mm.
Return JSON {"whole_mm": n, "half_visible": true|false, "thimble_numbers_seen": [...], "thimble": x, "reading_mm": y, "confidence": "high|low", "note": "..."}"""
for s in ('hd-qm-2021','xc-qm-2024','hd-em-2016'):
    for m in ('claude-opus-5-5','gemini-4-neon','gpt-6.1-sol'):
        r=kv.chat(m,[im(f'mic_{s}.png'),{"type":"text","text":Q}],timeout=600,tries=2)
        print(s,m,json.dumps(r,ensure_ascii=False)[:500],flush=True)
