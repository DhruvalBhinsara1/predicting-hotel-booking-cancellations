#!/usr/bin/env python3
import math, os

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, "build")
os.makedirs(OUT, exist_ok=True)

# ---- palette ----
INK="#141413"; CORAL="#cc785c"; CORALA="#a9583e"; MUTED="#6c6a64"; MUTEDS="#8e8b82"
HAIR="#e6dfd8"; CARD="#efe9de"; TEAL="#5db8a6"; ONDARK="#faf9f5"; ONDARKS="#a09d96"
DARKSOFT="#1f1e1b"; DARKELEV="#252320"

def spike(size=16, color=INK):
    """Anthropic-style radial sunburst mark."""
    c=size/2; r=size/2
    lines=[]
    n=12
    for i in range(n):
        a=(math.pi*2)*i/n - math.pi/2
        x1=c+math.cos(a)*r*0.30; y1=c+math.sin(a)*r*0.30
        x2=c+math.cos(a)*r; y2=c+math.sin(a)*r
        w=2.0 if i%3==0 else 1.2
        lines.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')
    return f'<svg class="mark" width="{size}" height="{size}" viewBox="0 0 {size} {size}">{"".join(lines)}</svg>'

def footer(label, page):
    return f'''<div class="footer">
      <div class="label">{spike(15, MUTEDS)}<span>{label}</span></div>
      <div class="page">{page} &nbsp;/&nbsp; 09</div>
    </div>'''

def reflect(text):
    return f'''<div class="reflect"><div class="bar"></div><p>{text}</p></div>'''

def net_svg(layers, w, h, node_r, edge_color, node_fill, node_stroke,
            accent_edges=True, accent=CORAL, edge_w=1.0, edge_alpha=0.5):
    """layers: list of node counts (visual). returns svg edges+nodes."""
    cols=len(layers)
    xs=[ (w*(0.10+0.80*(i/(cols-1)))) for i in range(cols)]
    pos=[]
    for li,cnt in enumerate(layers):
        ys=[]
        for j in range(cnt):
            if cnt==1:
                y=h/2
            else:
                y=h*(0.16+0.68*(j/(cnt-1)))
            ys.append(y)
        pos.append(list(zip([xs[li]]*cnt, ys)))
    edges=[]
    for li in range(cols-1):
        for (x1,y1) in pos[li]:
            for (x2,y2) in pos[li+1]:
                col=edge_color; a=edge_alpha; ww=edge_w
                edges.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{ww}" opacity="{a}"/>')
    # a few accent edges
    acc=[]
    if accent_edges and cols>=2:
        import_pairs=[(0,0,1,0),(0,1,1,1),(1,1,2,0)]
        for li in range(cols-1):
            p1=pos[li][min(len(pos[li])-1, li)]
            p2=pos[li+1][0]
            acc.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{accent}" stroke-width="2.2" opacity="0.95"/>')
    nodes=[]
    for li,layer in enumerate(pos):
        for (x,y) in layer:
            nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{node_r}" fill="{node_fill}" stroke="{node_stroke}" stroke-width="1.5"/>')
    return "".join(edges)+"".join(acc)+"".join(nodes), pos, xs

HEAD='''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../style.css"></head><body>'''
FOOT='</body></html>'

def write(name, inner):
    open(os.path.join(OUT,name),"w").write(HEAD+inner+FOOT)

PROJ="Predicting Hotel Booking Cancellations"

# ============ SLIDE 1 — COVER ============
edges,pos,xs = net_svg([3,4,2,1], 360, 250, 7, "#cdc6b8", "#faf9f5", INK,
                       accent=CORAL, edge_alpha=0.6, edge_w=1.0)
ox=pos[-1][0]  # output node
# connectors from output to two outcome cards drawn in HTML; net occupies left
cover_net=f'''<svg width="430" height="250" viewBox="0 0 430 250">{edges}
  <text x="36" y="244" font-family="Inter" font-size="12" fill="{MUTEDS}" letter-spacing="1.5">INPUT</text>
  <text x="392" y="244" font-family="Inter" font-size="12" fill="{MUTEDS}" letter-spacing="1.5">OUT</text>
</svg>'''

s1=f'''<div class="slide">
  <div class="row">
    <span class="badge-coral">Case Study</span>
    <span class="badge-pill">Machine Learning · PyTorch</span>
  </div>
  <div style="height:64px"></div>
  <h1 class="cover">Predicting Hotel<br>Booking<br>Cancellations</h1>
  <div style="height:30px"></div>
  <p class="lead" style="max-width:720px;font-size:27px;">A PyTorch neural network trained on
   <span style="color:var(--ink);font-weight:500;">40,060</span> real hotel bookings to flag
   reservations at risk of cancellation — before the guest ever arrives.</p>
  <div style="height:26px"></div>
  {reflect("What I really learned wasn&rsquo;t how to build the network &mdash; it was how much happens before the data ever reaches it.")}
  <div class="spacer"></div>
  <div style="display:flex;align-items:center;gap:34px;background:var(--soft);
       border:1px solid var(--hairline);border-radius:20px;padding:40px 44px;">
    <div style="flex:none">{cover_net}</div>
    <div style="display:flex;flex-direction:column;gap:14px;flex:1">
      <div style="display:flex;align-items:center;gap:14px;">
        <span style="width:11px;height:11px;border-radius:50%;background:var(--teal);flex:none"></span>
        <span style="font-weight:600;font-size:21px;color:var(--ink)">Not cancelled</span>
        <span style="margin-left:auto;font-family:var(--mono);font-size:15px;color:var(--muted)">72.2%</span>
      </div>
      <div style="height:1px;background:var(--hairline)"></div>
      <div style="display:flex;align-items:center;gap:14px;">
        <span style="width:11px;height:11px;border-radius:50%;background:var(--coral);flex:none"></span>
        <span style="font-weight:600;font-size:21px;color:var(--ink)">Cancelled</span>
        <span style="margin-left:auto;font-family:var(--mono);font-size:15px;color:var(--muted)">27.8%</span>
      </div>
    </div>
  </div>
  {footer(PROJ, "01")}
</div>'''
write("slide-1.html", s1)

# ============ SLIDE 2 — THE DATA ============
def stat(num, cap, kicker, coral=False):
    cls=" coral" if coral else ""
    return f'''<div class="stat">
      <div class="kicker">{kicker}</div>
      <div><div class="num{cls}">{num}</div><div class="cap">{cap}</div></div>
    </div>'''
s2=f'''<div class="slide">
  <div class="eyebrow">01 — The data</div>
  <div style="height:22px"></div>
  <h2 class="head">The data</h2>
  <div style="height:18px"></div>
  <p class="lead" style="max-width:760px">A subset of a real-world resort-hotel dataset from Kaggle —
     every row a real reservation, its booking window, party size, and final outcome.</p>
  <div style="height:30px"></div>
  {reflect("The first thing I checked wasn&rsquo;t the features &mdash; it was the balance. With 72% never cancelling, plain accuracy would flatter any model. So I planned my evaluation before my architecture.")}
  <div class="spacer"></div>
  <div class="grid2">
    {stat("40,060","Real bookings analyzed","Volume")}
    {stat("31","Raw features per booking","Breadth")}
    {stat("27.8%","Of bookings end in cancellation","Signal", coral=True)}
    {stat("1","Resort hotel, multi-year history","Source")}
  </div>
  {footer(PROJ, "02")}
</div>'''
write("slide-2.html", s2)

# ============ SLIDE 3 — THE CHALLENGE ============
arrow_down=f'''<svg width="40" height="46" viewBox="0 0 40 46"><line x1="20" y1="2" x2="20" y2="34" stroke="{CORAL}" stroke-width="2"/><path d="M11 30 L20 42 L29 30" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
s3=f'''<div class="slide">
  <div class="eyebrow">02 — The challenge</div>
  <div style="height:22px"></div>
  <h2 class="head">The challenge</h2>
  <div style="height:20px"></div>
  <p class="lead" style="max-width:740px">Predict whether a guest will cancel a booking
     <em style="font-style:italic;color:var(--ink)">before they ever arrive</em> — turning raw
     reservation details into a single, actionable signal.</p>
  <div class="spacer"></div>
  <div style="display:flex;flex-direction:column;align-items:center;gap:6px;">
    <div class="chip" style="width:560px;text-align:center;">
      <div class="t">Booking details</div>
      <div class="s">Lead time · stay length · party size · deposit · season · room type</div>
    </div>
    <div>{arrow_down}</div>
    <div style="width:560px;background:var(--dark);border-radius:14px;padding:26px 30px;
         text-align:center;display:flex;align-items:center;justify-content:center;gap:14px;">
      {spike(20, CORAL)}
      <span style="color:var(--on-dark);font-weight:600;font-size:22px;">Neural network</span>
      <span style="color:var(--on-dark-soft);font-family:var(--mono);font-size:15px;">P(cancel)</span>
    </div>
    <div>{arrow_down}</div>
    <div style="display:flex;gap:22px;width:560px;">
      <div class="chip" style="flex:1;text-align:center;border-color:#d8c4ba;">
        <div style="display:flex;justify-content:center;gap:10px;align-items:center">
          <span style="width:10px;height:10px;border-radius:50%;background:var(--coral)"></span>
          <span class="t">Cancelled</span></div>
      </div>
      <div class="chip" style="flex:1;text-align:center;">
        <div style="display:flex;justify-content:center;gap:10px;align-items:center">
          <span style="width:10px;height:10px;border-radius:50%;background:var(--teal)"></span>
          <span class="t">Not cancelled</span></div>
      </div>
    </div>
  </div>
  <div class="spacer"></div>
  {reflect("I framed it as one number a front desk could act on &mdash; not a dashboard. That decision shaped everything downstream.")}
  {footer(PROJ, "03")}
</div>'''
write("slide-3.html", s3)

# ============ SLIDE 4 — DATA PREPARATION ============
def step(i,t,s,meta):
    return f'''<div class="step"><div class="idx">{i}</div>
      <div class="body"><div class="t">{t}</div><div class="s">{s}</div>
      <div class="meta">{meta}</div></div></div>'''
s4=f'''<div class="slide">
  <div class="eyebrow">03 — Preparation</div>
  <div style="height:22px"></div>
  <h2 class="head">Preparing the data</h2>
  <div style="height:14px"></div>
  <p class="lead" style="max-width:720px">Four deliberate passes turn messy reservation records
     into clean numeric tensors a network can learn from.</p>
  <div style="height:24px"></div>
  {reflect("This is where most of my time actually went &mdash; and where I caught a subtle leak: reservation_status encodes the answer. Dropping it kept the evaluation honest.")}
  <div class="spacer"></div>
  {step("01","Resolve missing values","Drop sparse, leak-prone columns — country, agent, company and the reservation-status date.","–7 columns")}
  <div class="rule"></div>
  {step("02","Encode categoricals","Ordinal-encode meal plans; one-hot encode months, room types, segments and deposit terms.","9 categoricals → 65 features")}
  <div class="rule"></div>
  {step("03","Convert to tensors","Cast features and labels into float PyTorch tensors ready for the autograd engine.","torch.tensor(dtype=float)")}
  <div class="rule"></div>
  {step("04","Split train & test","Hold out 20% for honest evaluation, with a fixed seed for reproducibility.","32,048 train · 8,012 test")}
  <div class="spacer"></div>
  {footer(PROJ, "04")}
</div>'''
write("slide-4.html", s4)

# ============ SLIDE 5 — ARCHITECTURE AS A DATA PIPELINE (DARK) ============
mini_edges,_,_ = net_svg([3,2,1], 70, 44, 4, "#5a564d", "#cc785c", "#cc785c",
                         accent_edges=False, edge_alpha=0.7, edge_w=1.0)
mini_net=f'<svg width="74" height="44" viewBox="0 0 70 44">{mini_edges}</svg>'
arrow_dn=f'''<svg width="22" height="26" viewBox="0 0 22 26"><line x1="11" y1="1" x2="11" y2="17" stroke="{CORAL}" stroke-width="1.8"/><path d="M5 14 L11 23 L17 14" fill="none" stroke="{CORAL}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

def pstage(title, detail, highlight=False, glyph=""):
    bg = "#211f1b" if highlight else DARKELEV
    bar = f'<span style="width:3px;align-self:stretch;background:{CORAL};border-radius:2px;flex:none"></span>' if highlight else ''
    g = f'<div style="flex:none">{glyph}</div>' if glyph else ''
    tcol = "#fff" if highlight else ONDARK
    return f'''<div style="display:flex;gap:18px;align-items:center;background:{bg};
        border-radius:14px;padding:20px 24px;">{bar}
      <div style="flex:1">
        <div style="font-weight:600;font-size:20px;color:{tcol}">{title}</div>
        <div style="font-family:var(--mono);font-size:14px;color:{ONDARKS};margin-top:4px;letter-spacing:-.2px">{detail}</div>
      </div>{g}</div>'''

def arrow_row():
    return f'<div style="display:flex;justify-content:center;padding:3px 0">{arrow_dn}</div>'

pipe = (
  pstage("Raw bookings", "31 columns · dates · party size · deposits · history")
  + arrow_row()
  + pstage("Preprocessing", "drop leaks · ordinal + one-hot encode · 80 / 20 split")
  + arrow_row()
  + pstage("Engineered features", "65 model-ready inputs · seasonality · lead time · deposit terms")
  + arrow_row()
  + pstage("Neural network", "65 &rarr; 36 &rarr; 18 &rarr; 1 · ReLU · Sigmoid", highlight=True, glyph=mini_net)
  + arrow_row()
  + pstage("Prediction", "P(cancel) &isin; [0, 1] &middot; threshold at 0.5")
)
s5=f'''<div class="slide dark">
  <div class="eyebrow">04 — Architecture</div>
  <div style="height:22px"></div>
  <h2 class="head">The model in context</h2>
  <div style="height:14px"></div>
  <p class="lead" style="max-width:730px">The network is one stage in a longer pipeline. Most of the
     work happens upstream — turning raw bookings into features worth learning from.</p>
  <div style="height:26px"></div>
  {pipe}
  <div style="height:26px"></div>
  {reflect("The architecture was the easy part. Deciding what to feed it was the real design work.")}
  {footer(PROJ, "05")}
</div>'''
write("slide-5.html", s5)

# ============ SLIDE 6 — TRAINING (loss curve) ============
pts=[(100,0.3975),(200,0.3625),(300,0.3537),(400,0.3442),(500,0.3399),
     (600,0.3339),(700,0.3353),(800,0.3315),(900,0.3263),(1000,0.3247)]
PW,PH=760,420; PX,PY=70,20  # plot inner offsets
xmin,xmax=100,1000; ymin,ymax=0.31,0.41
def px(e): return PX+(e-xmin)/(xmax-xmin)*(PW-PX-10)
def py(v): return PY+(1-(v-ymin)/(ymax-ymin))*(PH-PY-50)
# gridlines y
grid=""
for v in [0.40,0.38,0.36,0.34,0.32]:
    yy=py(v)
    grid+=f'<line x1="{PX}" y1="{yy:.1f}" x2="{PW-10}" y2="{yy:.1f}" stroke="{HAIR}" stroke-width="1"/>'
    grid+=f'<text x="{PX-12}" y="{yy+4:.1f}" text-anchor="end" font-family="JetBrains Mono" font-size="13" fill="{MUTEDS}">{v:.2f}</text>'
# x ticks
for e in [100,400,700,1000]:
    xx=px(e)
    anc="middle"
    if e==100: anc="start"; xx-=4
    if e==1000: anc="end"; xx+=4
    grid+=f'<text x="{xx:.1f}" y="{PH-22}" text-anchor="{anc}" font-family="JetBrains Mono" font-size="13" fill="{MUTEDS}">{e}</text>'
# smooth path (catmull-rom -> bezier)
P=[(px(e),py(v)) for e,v in pts]
def smooth(P):
    d=f"M{P[0][0]:.1f},{P[0][1]:.1f}"
    for i in range(len(P)-1):
        p0=P[i-1] if i>0 else P[i]; p1=P[i]; p2=P[i+1]; p3=P[i+2] if i+2<len(P) else P[i+1]
        c1x=p1[0]+(p2[0]-p0[0])/6; c1y=p1[1]+(p2[1]-p0[1])/6
        c2x=p2[0]-(p3[0]-p1[0])/6; c2y=p2[1]-(p3[1]-p1[1])/6
        d+=f" C{c1x:.1f},{c1y:.1f} {c2x:.1f},{c2y:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d
path=smooth(P)
area=path+f" L{P[-1][0]:.1f},{PH-50} L{P[0][0]:.1f},{PH-50} Z"
dots="".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#faf9f5" stroke="{CORAL}" stroke-width="2"/>' for x,y in P)
chart=f'''<svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">
  {grid}
  <path d="{area}" fill="{CORAL}" opacity="0.07"/>
  <path d="{path}" fill="none" stroke="{CORAL}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  {dots}
  <text x="{PX-12}" y="{PY+2}" font-family="Inter" font-size="13" fill="{MUTEDS}"></text>
</svg>'''
s6=f'''<div class="slide">
  <div class="eyebrow">05 — Training</div>
  <div style="height:22px"></div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;">
    <h2 class="head">Training the network</h2>
  </div>
  <div style="height:10px"></div>
  <p class="lead" style="max-width:660px">Binary cross-entropy loss over 1,000 epochs of full-batch
     gradient descent with the Adam optimizer.</p>
  <div style="height:22px"></div>
  {reflect("The loss flattened early. That told me the ceiling wasn&rsquo;t the model &mdash; it was the information in my features.")}
  <div class="spacer"></div>
  <div style="position:relative">
    <div style="font-family:var(--mono);font-size:13px;color:var(--muted-soft);
         margin-bottom:6px;letter-spacing:.5px;">BCE LOSS</div>
    {chart}
    <div style="text-align:center;font-family:var(--mono);font-size:13px;color:var(--muted-soft);margin-top:4px;">EPOCH</div>
    <div style="position:absolute;top:34px;right:6px;background:var(--dark);color:var(--on-dark);
         border-radius:14px;padding:20px 24px;min-width:188px;">
      <div style="font-size:12px;letter-spacing:1.6px;text-transform:uppercase;color:var(--on-dark-soft);font-weight:600">Final epoch</div>
      <div style="font-family:var(--serif);font-weight:600;font-size:46px;line-height:1.05;margin-top:8px;">0.325</div>
      <div style="font-size:14px;color:var(--on-dark-soft);margin-top:2px">BCE loss · train acc 84.5%</div>
    </div>
  </div>
  <div class="spacer"></div>
  {footer(PROJ, "06")}
</div>'''
write("slide-6.html", s6)

# ============ SLIDE 7 — PREDICTIONS (confusion matrix) ============
# counts
cm=[[5218,580],[709,1505]]  # rows actual: kept, cancelled ; cols pred kept, cancelled
maxv=5218
def cell(v,correct):
    base=CORAL if correct else "#cbb6ab"
    alpha=0.10+0.80*(v/maxv) if correct else 0.10+0.30*(v/maxv)
    txt= "#141413" if alpha<0.55 else "#faf9f5"
    pct=v/8012*100
    return f'''<div style="background:rgba(204,120,92,{alpha:.3f});border-radius:12px;
       padding:30px;display:flex;flex-direction:column;justify-content:center;align-items:center;min-height:150px;">
       <div style="font-family:var(--serif);font-weight:600;font-size:54px;line-height:1;color:{txt}">{v:,}</div>
       <div style="font-size:14px;color:{txt};opacity:.7;margin-top:8px;font-family:var(--mono)">{pct:.1f}%</div>
    </div>'''
s7=f'''<div class="slide">
  <div class="eyebrow">06 — Business insight</div>
  <div style="height:22px"></div>
  <h2 class="head">What the model is worth</h2>
  <div style="height:12px"></div>
  <p class="lead" style="max-width:710px">On 8,012 unseen bookings, the question isn&rsquo;t just accuracy —
     it&rsquo;s whether the predictions are good enough to act on. The diagonal is correct.</p>
  <div class="spacer"></div>
  <div style="display:grid;grid-template-columns:120px 1fr 1fr;gap:14px;align-items:center;">
    <div></div>
    <div style="text-align:center;font-size:14px;letter-spacing:1.4px;text-transform:uppercase;color:var(--muted);font-weight:600">Pred · Kept</div>
    <div style="text-align:center;font-size:14px;letter-spacing:1.4px;text-transform:uppercase;color:var(--muted);font-weight:600">Pred · Cancelled</div>
    <div style="font-size:14px;letter-spacing:1.4px;text-transform:uppercase;color:var(--muted);font-weight:600;text-align:right;padding-right:6px">Actual<br>Kept</div>
    {cell(cm[0][0],True)}{cell(cm[0][1],False)}
    <div style="font-size:14px;letter-spacing:1.4px;text-transform:uppercase;color:var(--muted);font-weight:600;text-align:right;padding-right:6px">Actual<br>Cancelled</div>
    {cell(cm[1][0],False)}{cell(cm[1][1],True)}
  </div>
  <div style="height:26px"></div>
  <div style="display:flex;gap:18px;align-items:stretch;">
    <div class="insight" style="flex:1.5;">
      <div class="t">What it means for the hotel</div>
      <p>The model flags <b>two of every three</b> cancellations (68% recall) and is right <b>72%</b>
         of the time it raises one. Each early flag is a room that can be rebooked or a deposit rule
         that can apply — while the 580 false alarms cost little more than a courtesy reminder.</p>
    </div>
    <div class="stat" style="flex:1;min-height:auto;padding:28px 30px;justify-content:center;gap:18px;">
      <div><div class="kicker">Accuracy</div><div class="num" style="font-size:46px;margin-top:4px">83.9%</div></div>
      <div style="height:1px;background:var(--hairline)"></div>
      <div style="display:flex;gap:24px;">
        <div><div class="kicker">Precision</div><div class="num coral" style="font-size:34px;margin-top:4px">72%</div></div>
        <div><div class="kicker">Recall</div><div class="num" style="font-size:34px;margin-top:4px">68%</div></div>
      </div>
    </div>
  </div>
  <div style="height:22px"></div>
  {reflect("Accuracy looked great at 84% &mdash; but recall is the number a hotel would live with. That gap is where the real judgement was.")}
  <div class="spacer"></div>
  {footer(PROJ, "07")}
</div>'''
write("slide-7.html", s7)

# ============ SLIDE 8 — WHAT SURPRISED ME (cream) ============
def surprise(n, title, body):
    return f'''<div style="background:var(--card);border-radius:16px;padding:28px 32px;
        display:flex;gap:22px;align-items:flex-start;">
      <div style="font-family:var(--serif);font-weight:600;font-size:30px;color:var(--coral);
           line-height:1;flex:none;width:38px">{n}</div>
      <div><div style="font-weight:600;font-size:22px;color:var(--ink)">{title}</div>
      <div style="font-size:18px;line-height:1.5;color:var(--body);margin-top:8px">{body}</div></div>
    </div>'''
s8=f'''<div class="slide">
  <div class="eyebrow">07 — What surprised me</div>
  <div style="height:22px"></div>
  <h2 class="head">What surprised me</h2>
  <div style="height:14px"></div>
  <p class="lead" style="max-width:740px">I expected the neural network to be the hard part. It wasn&rsquo;t.
     Three quieter stages did the heavy lifting — and reshaped how I&rsquo;ll approach the next problem.</p>
  <div class="spacer"></div>
  <div style="display:flex;flex-direction:column;gap:18px;">
    {surprise("01","Cleaning shaped the outcome","Choosing which columns to drop — and catching the leak hidden in reservation_status — changed results more than any layer I added.")}
    {surprise("02","Features carried the signal","Encoding seasonality, deposit type, and lead time gave the model most of what it needed to separate cancellations from kept bookings.")}
    {surprise("03","Evaluation kept me honest","With 72% of bookings never cancelling, precision, recall, and the confusion matrix told the truth that headline accuracy hid.")}
  </div>
  <div class="spacer"></div>
  {footer(PROJ, "08")}
</div>'''
write("slide-8.html", s8)

# ============ SLIDE 9 — TAKEAWAY (CORAL) ============
s9=f'''<div class="slide coral">
  <div class="eyebrow">08 — Takeaway</div>
  <div class="spacer"></div>
  <div style="font-family:var(--serif);font-weight:600;font-size:42px;line-height:1.05;opacity:.5;margin-bottom:8px">&ldquo;</div>
  <h2 class="serif" style="font-size:66px;line-height:1.08;letter-spacing:-1.8px;color:#fff;max-width:900px">
    I came for the neural network. The real work was the data.</h2>
  <div style="height:34px"></div>
  <p style="font-size:24px;line-height:1.55;color:rgba(255,255,255,.88);max-width:780px;font-family:var(--sans)">
    Cleaning, feature engineering, and honest evaluation moved accuracy more than any extra layer could.
    A simple two-layer model on well-prepared data already reached
    <span style="font-weight:600;color:#fff">84%</span> — proof that
    <span style="font-weight:600;color:#fff">cleaner data often beats a more complex model</span>.</p>
  <div class="spacer"></div>
  <div style="display:flex;align-items:center;gap:14px;border-top:1px solid rgba(255,255,255,.28);padding-top:28px;">
    {spike(20,'#ffffff')}
    <span style="font-weight:600;font-size:18px;color:#fff">{PROJ}</span>
    <span style="margin-left:auto;font-family:var(--mono);font-size:15px;color:rgba(255,255,255,.82)">PyTorch · scikit-learn · 09 / 09</span>
  </div>
</div>'''
write("slide-9.html", s9)

# ============ COMBINED PDF SOURCE ============
slides_inner=[s1,s2,s3,s4,s5,s6,s7,s8,s9]
print_css='''<style>
@page{ size:11.25in 14.0625in; margin:0; }
html,body{ width:auto; height:auto; overflow:visible; }
.slide{ page-break-after:always; }
.slide:last-child{ page-break-after:auto; }
</style>'''
allhtml='<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../style.css">'+print_css+'</head><body>'+"".join(slides_inner)+'</body></html>'
open(os.path.join(OUT,"all.html"),"w").write(allhtml)

print("built 9 slides + all.html")
