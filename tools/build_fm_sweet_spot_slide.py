import math

# ---------- polar diagram (plan view) ----------
S = 34          # px per metre
OX, OY = 150, 112
def P(r, t): return (OX + S*r*math.cos(t), OY - S*r*math.sin(t))
def path(pts, close=False):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return d + (' Z' if close else '')
card = [P(2*(1+math.cos(t)), t) for t in [i*2*math.pi/400 for i in range(401)]]
a = math.pi/3
seg_outer = [P(2*(1+math.cos(t)), t) for t in [-a + i*2*a/120 for i in range(121)]]
seg_inner = [P(3, t) for t in [a - i*2*a/80 for i in range(81)]]
region = path(seg_outer + seg_inner, True)
circle = path([P(3, t) for t in [i*2*math.pi/200 for i in range(201)]])

diagram = f'''
<svg viewBox="0 0 640 230" width="640" height="230" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Serif">
  <rect x="0" y="0" width="640" height="230" fill="#f3f7f9"/>
  <text x="14" y="24" font-size="14" font-weight="bold" fill="#1f3340">Plan view</text>
  <line x1="{OX-90}" y1="{OY}" x2="{OX+S*4+60}" y2="{OY}" stroke="#7b8a94" stroke-width="1.3"/>
  <text x="{OX+S*4+30}" y="{OY-8}" font-size="12" fill="#5b6a74">initial line</text>
  <path d="{region}" fill="#2f7d73" fill-opacity="0.28"/>
  <path d="{circle}" fill="none" stroke="#b07d1f" stroke-width="1.6" stroke-dasharray="6 5"/>
  <path d="{path(card)}" fill="none" stroke="#1f6b62" stroke-width="2.6"/>
  <circle cx="{OX}" cy="{OY}" r="4.5" fill="#1f3340"/>
  <text x="{OX-16}" y="{OY+20}" font-size="14" fill="#1f3340">O</text>
  <line x1="{OX}" y1="{OY+40}" x2="{OX+S*3}" y2="{OY+40}" stroke="#7b8a94" stroke-width="1" marker-end="url(#ar)" marker-start="url(#ar2)" opacity="0"/>
  <text x="{P(3, 3.9)[0]-50}" y="{P(3, 3.9)[1]+14}" font-size="13" fill="#9a6a14">r = 3</text>
  <text x="{P(2*(1+math.cos(1.0)),1.0)[0]+8}" y="{P(2*(1+math.cos(1.0)),1.0)[1]-6}" font-size="13" fill="#1f6b62">r = 2(1 + cos θ)</text>
  <text x="{OX+S*4+4}" y="{OY+18}" font-size="12" fill="#5b6a74">4</text>
  <g transform="translate(430,60)" font-size="13" fill="#1f3340">
    <rect x="0" y="0" width="16" height="12" fill="#2f7d73" fill-opacity="0.35"/>
    <text x="24" y="11">pickup region with r ≥ 3</text>
    <line x1="0" y1="32" x2="16" y2="32" stroke="#b07d1f" stroke-width="1.6" stroke-dasharray="5 4"/>
    <text x="24" y="36">3 m from the microphone</text>
    <text x="0" y="66" fill="#5b6a74">O = microphone</text>
  </g>
</svg>'''

# ---------- illustration ----------
# cardioid drawn on the stage floor in perspective, pointing towards the viewer-right
fx, fy = 300, 318          # mic base on floor
def floor(r, t):
    x = 46*r*math.cos(t); z = 46*r*math.sin(t)
    return (fx + x*0.98 + z*0.35, fy + z*0.30 - x*0.06)
glow = path([floor(2*(1+math.cos(t)), t) for t in [i*2*math.pi/300 for i in range(301)]], True)
ring3 = path([floor(3, t) for t in [i*2*math.pi/200 for i in range(201)]], True)

waves = ''.join(
    f'<path d="M{360+k*34},{132-k*16} q{18+k*4},{58+k*16} 0,{116+k*32}" fill="none" stroke="#9fe3d6" stroke-opacity="{0.55-k*0.12:.2f}" stroke-width="3" stroke-linecap="round"/>'
    for k in range(4))

illus = f'''
<svg viewBox="0 0 760 400" width="760" height="400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#151a3a"/><stop offset="0.62" stop-color="#2b1f4d"/><stop offset="1" stop-color="#120f24"/>
    </linearGradient>
    <radialGradient id="spot" cx="0.42" cy="0.0" r="0.9">
      <stop offset="0" stop-color="#fff6d8" stop-opacity="0.55"/><stop offset="0.55" stop-color="#ffd98a" stop-opacity="0.10"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2a2140"/><stop offset="1" stop-color="#0d0b18"/>
    </linearGradient>
    <linearGradient id="chrome" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#6c7380"/><stop offset="0.35" stop-color="#f4f6fa"/><stop offset="0.6" stop-color="#b9c0cc"/><stop offset="1" stop-color="#4d5360"/>
    </linearGradient>
    <radialGradient id="glowfill" cx="0.5" cy="0.5" r="0.6">
      <stop offset="0" stop-color="#4fe0c8" stop-opacity="0.45"/><stop offset="1" stop-color="#4fe0c8" stop-opacity="0.08"/>
    </radialGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
    <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
    <pattern id="grill" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="#2a2f39"/></pattern>
  </defs>
  <rect width="760" height="400" fill="url(#bg)"/>
  <!-- stage lights -->
  <g fill="#ffe9b0">{''.join(f'<circle cx="{40+i*62}" cy="22" r="{3+(i%3)}" opacity="{0.35+0.2*(i%2)}"/>' for i in range(12))}</g>
  <polygon points="250,0 380,0 610,330 40,330" fill="url(#spot)"/>
  <rect x="0" y="250" width="760" height="150" fill="url(#floor)"/>
  <line x1="0" y1="250" x2="760" y2="250" stroke="#4a3d6a" stroke-width="2"/>
  <!-- cardioid glow on floor -->
  <path d="{glow}" fill="url(#glowfill)"/>
  <path d="{glow}" fill="none" stroke="#5ef0d6" stroke-width="7" opacity="0.6" filter="url(#blur)"/>
  <path d="{glow}" fill="none" stroke="#a8fff0" stroke-width="2.4"/>
  <path d="{ring3}" fill="none" stroke="#f2c063" stroke-width="1.8" stroke-dasharray="8 7" opacity="0.85"/>
  <!-- stand -->
  <ellipse cx="{fx}" cy="{fy+4}" rx="40" ry="9" fill="#05040a" opacity="0.7"/>
  <path d="M{fx-34},{fy+2} L{fx},{fy-10} L{fx+34},{fy+2}" stroke="#3a3f4a" stroke-width="5" fill="none" stroke-linecap="round"/>
  <rect x="{fx-3.5}" y="140" width="7" height="{fy-140-6}" fill="url(#chrome)"/>
  <rect x="{fx-7}" y="196" width="14" height="10" rx="2" fill="#2d323c"/>
  <!-- vintage mic head -->
  <g transform="translate({fx},118) rotate(-12)">
    <rect x="-30" y="-58" width="60" height="96" rx="30" fill="url(#chrome)"/>
    <rect x="-24" y="-50" width="48" height="80" rx="24" fill="url(#grill)" opacity="0.85"/>
    <rect x="-30" y="-12" width="60" height="9" fill="#c9cfd8"/>
    <rect x="-8" y="38" width="16" height="22" rx="3" fill="#7a818e"/>
  </g>
  {waves}
  <!-- music notes -->
  <g fill="#f2c063" opacity="0.85">
    <circle cx="560" cy="120" r="7"/><rect x="565" y="84" width="3" height="37"/><path d="M565,84 q18,6 14,24 q-2,-12 -14,-14z"/>
    <circle cx="612" cy="170" r="6"/><rect x="616" y="140" width="3" height="31"/>
  </g>
  <text x="14" y="392" font-family="DejaVu Serif" font-size="11" fill="#b9b2d6" opacity="0.85">Illustration • fictional scenario</text>
</svg>'''

def strip(items):
    col = {'g': '#b9ddd5', 'a': '#f3d9a4', 'x': '#dedede'}
    return ''.join(f'<span style="background:{col[c]}">{n}</span>' for n, c in items)

boards = [('Edexcel', 'g'), ('AQA', 'g'), ('OCR A', 'g'), ('OCR B (MEI)', 'g'), ('WJEC', 'g'),
          ('CCEA', 'x'), ('Edexcel IAL', 'a'), ('Cambridge', 'g')]

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0}}
body{{width:1600px;height:900px;background:#fff;font-family:"DejaVu Serif",serif;color:#1a1a1a;position:relative;overflow:hidden}}
h1{{position:absolute;left:80px;top:28px;margin:0;font-size:60px;font-weight:bold;letter-spacing:-0.3px}}
.lvl{{position:absolute;left:82px;top:116px;font-size:38px;font-weight:bold;color:#2f7d73}}
.txt{{position:absolute;left:82px;top:190px;width:640px;font-size:20.5px;line-height:1.55}}
.txt p{{margin:0 0 16px}}
.eq{{text-align:center;font-size:25px;margin:4px 0 14px !important}}
.part{{padding-left:0}}
.alt h4{{margin:22px 0 4px;color:#7b5b9e;font-size:20px}}
.alt p{{color:#7b5b9e;margin:0}}
.ill{{position:absolute;left:760px;top:120px;width:760px;height:400px;border-radius:4px;overflow:hidden}}
.dia{{position:absolute;left:880px;top:560px}}
.note{{position:absolute;left:82px;top:796px;font-size:15px;color:#666}}
.strip{{position:absolute;left:80px;top:826px;display:flex;gap:6px}}
.strip span{{width:172px;height:40px;display:flex;align-items:center;justify-content:center;font-size:17px;color:#333;border-radius:3px}}
</style></head><body>
<h1>Challenge: The microphone’s sweet spot</h1>
<div class="lvl">(Level 4)</div>
<div class="txt">
<p>A studio microphone picks up sound in a heart-shaped region called a cardioid. Seen from above, with the microphone at the pole O facing along the initial line, the region’s edge is</p>
<p class="eq">r = 2(1 + cos θ),&nbsp;&nbsp; 0 ≤ θ &lt; 2π,</p>
<p>where r is measured in metres.</p>
<p>(a) Sketch the curve. State how far in front of the microphone a singer can stand and still be picked up.</p>
<p>(b) Show that the area of the pickup region is 6π m².</p>
<p>(c) Singers must stand at least 3 m from the microphone. Find the exact area of the part of the pickup region where r&nbsp;≥&nbsp;3.</p>
<div class="alt"><h4>A second way?</h4><p>Would the answer to (b) change for r = 2(1 − cos θ)? Explain without integrating.</p></div>
</div>
<div class="ill">{illus}</div>
<div class="dia">{diagram}</div>
<div class="note">Green: polar curves and areas (A-level content). Amber: Edexcel IAL — Further Pure 2. Grey: CCEA — polar coordinates are not in the specification.</div>
<div class="strip">{strip(boards)}</div>
</body></html>'''
open('/home/claude/work/slide.html', 'w').write(html)
