import sys,base64,json
sys.path.insert(0,'/workspace/study/bin'); import kb_verify as kv
img={"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(open('/workspace/m09/tmp/kd1/cell.png','rb').read()).decode()}}
q="""Unit cell drawing (In-Se semiconductor; hexagonal-looking prism with square? or rhombic base: base edge a pm, height c pm). Identify the cell shape (rectangular prism with square base, or hexagonal prism, or rhombic prism with 60/120 deg). List EVERY drawn atom by species (legend) and position class: corner (8 corners), edge (which edges: vertical / horizontal), face, or interior. Count: number of In and Se atoms at each position class. JSON {"cell_shape":"...","legend":"...","In":{"corner":n,"vertical_edge":n,"horizontal_edge":n,"face":n,"interior":n},"Se":{"corner":n,"vertical_edge":n,"horizontal_edge":n,"face":n,"interior":n},"note":"..."}"""
for m in ('claude-opus-5-5','gemini-4-neon','gpt-6.1-sol'):
    r=kv.chat(m,[img,{"type":"text","text":q}],timeout=600,tries=2); print(m,json.dumps(r,ensure_ascii=False)[:900],flush=True)
