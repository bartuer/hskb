import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
D='/workspace/m09/tmp/kd1/'
def im(p): return {"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(open(D+p,'rb').read()).decode()}}
J=[('h17_fig5.png','Multimeter schematic (图5): selector S connects terminal B to contacts 1, 2, 3. For EACH contact say what is in series/parallel with the meter G: shunt resistor in parallel (=current), battery (=ohmmeter), series resistor (=voltmeter). Also: terminal A and B -- which one is connected (through the circuit) to the NEGATIVE / positive pole of the internal battery? Red probe convention: current enters the meter through the red probe; in ohm mode the red probe connects to the battery NEGATIVE pole. JSON {"contact1":"...","contact2":"...","contact3":"...","battery_positive_side":"A or B","B_probe_colour":"red|black","reasoning":"..."}'),
   ('h17_fig6.png','Multimeter dial (图6). (a) Read the DC current scale for range 50 mA: which scale row, and where exactly is the needle (to 0.1 of the smallest division)? (b) Read the ohm scale: the needle position between which printed numbers, and the value (x1). JSON {"dc50_reading_mA": x, "dc_scale_note":"...", "ohm_scale_value": y, "ohm_note":"..."}'),
   ('h17_fig7.png','图7: several I vs Rx graphs labelled A B C D. Describe each curve shape (I on vertical axis?, starts at which value at Rx=0, decreasing how, linear/hyperbolic?). JSON {"A":"...","B":"...","C":"...","D":"..."}')]
for p,q in J:
    for m in ('claude-opus-5-5','gemini-4-neon','gpt-6.1-sol'):
        r=kv.chat(m,[im(p),{"type":"text","text":q}],timeout=600,tries=2); print(p,m,json.dumps(r,ensure_ascii=False)[:700],flush=True)
