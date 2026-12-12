import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
D='/workspace/m09/tmp/kd1/'
img={"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(open(D+'fig5_600.png','rb').read()).decode()}}
q="""Circuit figure of a multimeter: meter G, resistors R1, R3, R0, battery E, terminals A and B, selector S with contacts 1,2,3.
Trace the wires precisely. Answer:
(1) With S on contact 1: list the elements between A and B and how they are connected (is R1 in parallel with G, or in series with G?).
(2) With S on contact 2: the same.
(3) With S on contact 3: the same.
(4) The battery E symbol: which plate is longer (positive)? Is the positive plate on the side toward terminal B (via S/R0) or toward A?
JSON {"c1":"...","c2":"...","c3":"...","E_positive_toward":"A|B","explain":"..."}"""
for m in ('claude-opus-5-5','gemini-4-neon','gpt-6.1-sol'):
    r=kv.chat(m,[img,{"type":"text","text":q}],timeout=600,tries=2); print(m,json.dumps(r,ensure_ascii=False)[:900],flush=True)
