"""17 focus 1d-A verdicts (c16_yiqine_4, room 9f92d1). Evidence = run files in hskb review/keydiff-1dA/ (derive.py/.out, fk_spot.py/.out, vision reads)."""
import json,glob,sys
EV='review/keydiff-1dA/'
V={
 # ---- official confirmed by derivation / read (model error) ----
 'physics.bjgk.2024.q9': ('confirmed', 'D', '题干录入核对：本卷PDF的B项印作“t=6.2 s”，原卷为“t=0.2 s”（21世纪教育网原题、高途题库解析两处一致），已按原卷改回。推导：图乙 a=4sin(2.5πt)（周期0.8 s、振幅4 m/s²，D对）；以向上为正，x=−a/ω²。t=0时a=0，手机在平衡位置，弹力=mg≠0（A错）；t=0.2 s时a=+4>0，手机在平衡位置下方（B错）；0→0.2 s由平衡位置到最大位移，动能减小（C错）。官方D成立；模型答BD是按错印的6.2 s作答（a(6.2)=−4，在上方）。', 'derive.out bjgk-2024 q9; web: zy.21cnjy.com/24908748, gaotu.cn topic 475649505532870659'),
 'physics.hd-em.2017.q21.2': ('keep', None, '逐项推导：图5（600 dpi，三个模型一致）触点1为表头并联分流电阻（电流挡）、触点2接电池（欧姆挡）、触点3串联电阻（电压挡）；电池正极经R0接B，欧姆挡电流从B流出，B接黑表笔→①AC（=官方）；表盘读数21.0/21.0/22.0 mA、欧姆19×10=190 Ω→②21.0，1.9×10²（=官方）；中值15 Ω测2 kΩ选×100，换挡后短接调零→③BAD（=官方）。④：I=E/(R内+Rx)为递减双曲线，C对；官方选AC要求A图纵轴为1/I（1/I=(R内+Rx)/E是正截距直线），但本卷PDF中A、B两图纵轴没有任何标注（文字层只有C、D两图标I），按印刷图A不能判对。①②③已证，④取决于缺失的纵轴标注，暂保留。', 'derive.out hd-em-2017; fig5.out; hdem17.out; h17f7.out'),
 'physics.hd-em.2016.q21.1': ('confirmed', None, '原页高清（300 dpi）螺旋测微器三个模型结构化读数一致：固定刻度1 mm（0.5 mm线未露出）+ 可动刻度17.0×0.01 = 1.170 mm，与官方答案一致；此前的分歧来自低清晰度裁图误读。', 'micro.out hd-em-2016'),
 'physics.xc-qm.2024.q15.1': ('confirmed', None, '原页高清（300 dpi）螺旋测微器结构化读数：固定刻度0（0.5 mm线未露出），可动刻度36.7～37.0 格（三个模型：36.7、36.7、37.0）→ 0.367～0.370 mm，与官方0.367～0.369一致（估读位差别）。', 'micro.out xc-qm-2024'),
 'physics.xc-ym.2025.q20.1': ('keep', None, '推导（磁场正方向为x，盘面法线为z）：电子在盘面内以θ方向运动，射出要求洛伦兹力轴向分量与电场力相消。模式2（B,U）与模式3（−B,U）磁场反向而电场同向，故相消方向互为相反：一个模式在θ=90°、另一个在θ=270°。按原页表格（两模型读数一致：模式3为−B、U）不存在“三种模式均有电子射出”的同一方向，与官方“θ=90°方向三种模式均有”矛盾；若模式3的电势差为−U则官方成立。v0=U/(Bd)无分歧。表格是否漏印负号无法从原页确定，保留官方答案并标注。', 'derive.out xc-ym-2025; vision_reads.out'),
 'chemtry.hd-em.2025.q15.4': ('confirmed', None, '原页晶胞（600 dpi，三个模型计数一致；图例 ●=In、斜线圆=Se）：Se 8个顶点+上下底心2个+4个侧面各1个 → 1+1+2=4；In 4个侧面各1个 → 2；In:Se=1:2，化学式InSe₂，Z=2，密度=2×(115+79×2)/(N_A·a²c·10⁻³⁰)，与官方答案一致。模型此前答In₂Se₃是把侧面原子当作体内原子或图例看反。', 'derive.out hd-em-2025; cell.out'),
 'math.hd-qm.2018-li.q17.2': ('keep', None, '官方评分标准（本卷第16页）建系：E为原点，A₁(0,1/2,√3/2)，即默认翻折后△A₁DE为正三角形（A₁D=1）；按此位置推导 sin=√6/4（sympy：∠A₁ED=60°时√6/4，90°时1/2，120°时√2/4）。题干原文（docx方程逐字解码）只给“AD∥BC,CD⊥BC,BC=CD=1,AD=2,E为AD中点”，未给翻折角或A₁D的长度，第(Ⅰ)问的面面垂直对任意翻折角都成立。官方答案在其默认位置下正确，但题干条件不足，不能证明唯一答案；保留官方答案并标注所需的隐含条件。', 'derive.out hd-qm-2018-li q17.2; official solution p16'),
 # ---- not settleable: keep key-differs with the derivation's reason ----
 'math.hd-qm.2018-li.q15.1': ('keep', None, '推导：原卷（docx 中 MathType 方程逐字解码：“AD=3BC,AB=√7,∠ADB=π/3,∠C=π/6”）条件下，DB=DC=t、BC=√3t、AD=3√3t，余弦定理 7=27t²+t²−3√3t² → DC=√(7/(28−3√3))≈0.554；官方解答把 AD 当作 3·DC（即 AD=3x）解得 DC=1，只有当条件为“AD=√3BC”时才成立。题干与官方解答不一致：官方答案在原题字面条件下不成立，但无第二份公开答案，暂不改官方答案，保留并标注。', 'derive.out hd-qm-2018-li q15.1; docx oleObject82'),
 'math.hd-ym.2024.q21.1': ('keep', None, '推导：按定义 b_{t+1}=min{n>b_t, a_n>t}，对原卷印刷的数列 3,1,2,2,3,1,2,3 计算得 b1=1, b3=5（官方为 b3=6）。但该数列只有 8 项，而 m=3 时应有 m²=9 项——原卷数列少印一项；补成合法的 9 项数列时 b3 可为 5 或 6（如 3,1,2,2,1,3,1,2,3 得 6）。官方答案对应的完整数列无法从原页确定，保留官方答案并标注题干缺项。', 'derive.out hd-ym-2024 q21.1'),
 'physics.bjgk.2025.q20.3': ('keep', None, '推导：两种都常见的模型给出不同数值——能量判据 eEa≥|E₀|（电场力在一个轨道半径上做的功等于电离能）得 E≈2.57×10¹¹ N/C（=官方）；力判据 eE≥ke²/a²（外电场力克服库仑引力）得 E≈5.1×10¹¹ N/C（四个模型）。二者相差恰为 2 倍（|E₀|=ke²/2a）。官方采用能量判据，推导本身无误；题目“推导说明”允许不同模型，无法证明任一为唯一答案，保留官方。', 'derive.out bjgk-2025 q20.3'),
 'physics.bjgk.2025.q15.1': ('keep', None, '逐项：A错（单摆应在最低点开始计时）；B对；C的叙述“测电阻前两表笔短接、调欧姆调零旋钮使指针指欧姆零点”是标准正确操作。官方只给B；原卷（印刷版与题库一致）若C项原文另有限定（如“测量不同电阻时每次都要…”）则C可能为错，题库文本无此限定。无第二份公开答案，不改官方答案。', 'page text bjgk-2025 p5'),
 'physics.hd-qm.2021.q12.2': ('keep', None, '原页插图为模糊照片，结构化读数（三模型 × 三个裁图）在“是否露出0.5 mm刻线”上分歧：0.18～0.20 mm（未露出）与0.67 mm（露出，=官方0.673～0.677）。同题第11题用欧姆挡测得阻值约6 Ω、电阻率实验常用0.6～0.7 mm丝，支持官方；但刻线本身在原页不可辨认，无法由页面证明。', 'micro.out / micro2.out hd-qm-2021'),
 'physics.hd-em.2023.q16.3': ('keep', None, '推导：Rx≈5 Ω ≪ √(R_A·R_V)=√(0.2×3000)≈24.5 Ω，应采用电流表外接法，此时只有电压表分流引起误差、测量值偏小（C对）；B对；A错（多次测量减小偶然误差）。D“电流表分压导致测量值偏大”本身是对内接法的正确陈述，是否算对取决于是否限定“本实验电路”（官方按外接法判D错，答BC）。属于题意理解分歧，不能证明官方错。', 'derive.out hd-em-2023'),
 'physics.hd-ym-2026-fk.q21.2': ('keep', None, '推导（数值）：电子轴向速度 u∈[v0,v0+Δv]、横向速度 0～v、所有方位角；落点距轴 r=(2mw/eB)|sin(eBz/2mu)|。接收板从 d1 移到 d2：全方位叠加的光斑半径先减小后增大（Δv=0.05：0.060→0.031→0.063）；按官方解析只取单一方位的“阴影扇形”，面积也是先减小后增大（8.9e−5→2.4e−5→1.0e−4）。官方“逐渐增大”的解析只考虑了两粒子转角差增大，未计入 sin 因子随 z 的变化。a 问 Δd=2πmΔv/(eB) 无分歧。b 问疑官方有误，但缺第二份公开答案，暂不改，保留并标注推导。', 'fk_spot.py/.out'),
 'chemtry.xc-em.2022.q18.7': ('keep', None, '开放性填空“反应与____、微粒的浓度等有关”：官方“反应物的相对用量或氧化剂的种类”与模型“溶液的pH”都能由实验现象支持（A→E pH 由约11降到酸性，产物随之改变），无唯一可推导答案；网上公布答案与官方一致，保留官方并标注可接受答案。', 'reason only'),
}
KB=sys.argv[1]
files=set()
for f in glob.glob(f'{KB}/*/items/*.jsonl'):
    L=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]; ch=0
    for d in L:
        if d['id'] in V:
            kind,_,why,ev=V[d['id']]
            line='；第五轮（17 focus 1d-A，逐步推导/计算，c16_yiqine_4）：'+why
            base=(d.get('review_reason') or '').split('；第五轮（17 focus 1d-A')[0]
            d['review_reason']=base+line
            d['derivation']={'by':'c16_yiqine_4','room':'20261212T231659Z-9f92d1','verdict':kind,'evidence':EV+ev,'ts':'2026-12-13'}
            if kind=='confirmed':
                d['tags']=[t for t in d.get('tags') or [] if t!='needs_review']
                d['review_kind']='model-wrong'
                v=d.get('verify') or {}; v=v if isinstance(v,dict) else {'status':v}
                v['status']='official-confirmed'; v['note']='official key proved by derivation / high-resolution page read (17 focus 1d-A); models were wrong'
                d['verify']=v
                d['review_reason']='官方答案经逐步推导/原页高清读数证明成立（模型作答错误）：'+why
            ch+=1
    if ch:
        open(f,'w',encoding='utf-8').write(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in L)); files.add(f)
print(len(V),'verdicts;',sum(1 for v in V.values() if v[0]=='confirmed'),'confirmed;',sorted(files))
