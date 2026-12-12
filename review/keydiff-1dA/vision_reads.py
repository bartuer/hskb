import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
D='/workspace/m09/tmp/kd1/'
def im(p): return {"type":"image_url","image_url":{"url":"data:image/jpeg;base64,"+base64.b64encode(open(D+p,'rb').read()).decode()}}
J=[('math.hd-qm.2018-li.q15.1','pg_math_hd-qm-2018-li_4-04.jpg','Question 15 on this page (triangle ABC, point D on AC). Copy the given conditions EXACTLY, especially the relation between AD and BC (is it "AD=3BC", "AD=√3BC", "AD=3", ...?). JSON {"conditions":"..."}'),
   ('math.hd-qm.2018-li.q17.2','pg_math_hd-qm-2018-li_6-06.jpg','Question 17 (trapezoid ABCD folded along BE to A1BE). Copy the WHOLE stem exactly, every condition given about the folded figure (e.g. a length A1D, A1C, an angle, a perpendicularity), and sub-questions (I) (II) (III). JSON {"stem":"...","fold_condition":"<the condition fixing the folded position, or none>"}'),
   ('physics.bjgk.2024.q9','pg_physics_bjgk-2024_2-02.jpg','Question 9 (phone on a spring, acceleration a vs time t). Copy option B exactly -- what is the time value in option B (e.g. t=0.2 s or t=6.2 s)? Also read from graph 乙: the amplitude of a and the period. JSON {"optionB":"...","amplitude":"...","period":"..."}'),
   ('physics.xc-ym.2025.q20.1','pg_physics_xc-ym-2025_9-09.jpg','Question 20: copy the table of the three modes exactly (magnetic induction column and the M,N potential difference column for 模式1,2,3; include signs like -B, -U). JSON {"mode1":["B","U"],"mode2":[..],"mode3":[..]}')]
for i,p,q in J:
    for m in ('claude-opus-5-5','gemini-4-neon'):
        r=kv.chat(m,[im(p),{"type":"text","text":q}],timeout=600,tries=2)
        print(i,m,json.dumps(r,ensure_ascii=False)[:900],flush=True)
