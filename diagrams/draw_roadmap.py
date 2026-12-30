from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
W, H = 1400, 1870
BG, INK, MUTED = '#ffffff', '#1b2d43', '#647182'
GREEN, G_FILL = '#187647', '#e8f5ec'
ORANGE, O_FILL = '#c35f0b', '#fff0dc'
im = Image.new('RGB', (W,H), BG)
d = ImageDraw.Draw(im)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<title>Guitar amplifier: ten-stage build roadmap</title>',
       '<desc>Completed preparation checks in green, Stage 1 in orange, stages 2 through 10 unfilled. Updated 30 December 2026.</desc>',
       f'<rect width="100%" height="100%" fill="{BG}"/>']

def font(size,bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if bold else 'arial.ttf'),size)

def text(x,y,s,size=24,color=INK,bold=False):
    d.text((x,y),s,font=font(size,bold),fill=color)
    weight='700' if bold else '400'
    svg.append(f'<text x="{x}" y="{y}" dominant-baseline="text-before-edge" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

def rect(x,y,w,h,fill='white',stroke='#c8d0da',width=2,r=14):
    d.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=fill,outline=stroke,width=width)
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

def line(x1,y1,x2,y2,color='#c8d0da',width=3):
    d.line((x1,y1,x2,y2),fill=color,width=width)
    svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>')

def circle(x,y,r,fill,stroke,width=2):
    d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=stroke,width=width)
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

text(65,36,'Guitar amplifier build roadmap',44,bold=True)
text(67,101,'10 signal stages  •  Updated 30 December 2026',24,MUTED)

rect(820,100,25,25,G_FILL,GREEN,2,5); text(854,100,'Passed check',21,GREEN)
rect(1040,100,25,25,O_FILL,ORANGE,2,5); text(1074,100,'Current',21,ORANGE)
rect(1200,100,25,25,'white','#a0aab7',2,5); text(1234,100,'Pending',21,MUTED)

text(65,159,'PREPARATION — completed measurements, outside the ten signal stages',24,bold=True)
prep=[
    ('Adapter DC check','19.39 V measured','Output polarity identified'),
    ('Reference buffer: DC','VMID 9.7 V → VREF 9.7 V','Basic DC checkpoint passed'),
    ('ESP32 DAC source','1.63 V DC / 0.27 V AC','Source output checked'),
]
for i,(title,value,detail) in enumerate(prep):
    x=65+i*430
    rect(x,205,410,155,G_FILL,GREEN,2)
    text(x+19,223,'PASSED',17,GREEN,True)
    text(x+19,253,title,25,GREEN,True)
    text(x+19,293,value,23,INK)
    text(x+19,326,detail,20,GREEN)

text(65,383,'Before signal injection: recheck the separate ESP32 conditioner output.',22,MUTED)
line(65,431,1335,431)
text(65,458,'THE TEN AMPLIFIER STAGES',26,bold=True)
text(65,493,'Current work: Stage 1 preparation passed its DC check; build input protection next.',22,ORANGE)

stages=[
    ('Input protection + input buffer','TL084 U1B • unity gain • output pin 7'),
    ('Gain control','TL084 U1C • approximately 2–12× gain'),
    ('Drive / soft clipping','TL084 U1D • asymmetric clipping'),
    ('Three-band tone stack','Passive FMV • Bass, Middle and Treble'),
    ('Tone-stack recovery','TL084 U2A • approximately 8.5× gain'),
    ('Volume + Bright','Volume control and switchable brightness'),
    ('Presence','TL084 U2B • adjustable high-frequency emphasis'),
    ('Master volume + output buffer','Master control followed by TL084 U2C'),
    ('Headphone driver','NE5532 • mono signal to both headphone channels'),
    ('Speaker power amplifier','TPA3116D2 module → 8 Ω guitar speaker'),
]
start,step,height=548,117,94
line(105,start+height//2,105,start+9*step+height//2,'#c8d0da',4)
for i,(title,detail) in enumerate(stages):
    y=start+i*step
    current=i==0
    fill,stroke=(O_FILL,ORANGE) if current else ('white','#aab4c0')
    rect(160,y,1175,height,fill,stroke,3 if current else 2)
    circle(105,y+height//2,29,fill,stroke,3 if current else 2)
    number=str(i+1)
    tw=d.textlength(number,font=font(26,True))
    text(105-tw/2,y+height//2-17,number,26,ORANGE if current else INK,True)
    text(184,y+13,title,29,INK,True)
    text(184,y+53,detail,23,MUTED)
    status='CURRENT' if current else 'Pending'
    text(1175,y+18,status,20,ORANGE if current else MUTED,current)

line(65,1744,1335,1744)
text(65,1770,'No signal stage is complete yet. Green marks the preparation checks actually passed.',23,bold=True)
text(65,1810,'Reference buffer verified in DC only; audio, load behaviour and waveform tests are still pending.',22,MUTED)
svg.append('</svg>')
png=ROOT/'Guitar-Amp-Roadmap.png'
vector=ROOT/'Guitar-Amp-Roadmap.svg'
im.save(png)
vector.write_text('\n'.join(svg),encoding='utf-8')
print(png)
print(vector)
