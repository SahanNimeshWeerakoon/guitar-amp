from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).with_name('current-setup-placement.png')
im = Image.new('RGB', (1800, 1160), '#f3f6fa')
d = ImageDraw.Draw(im)
INK, BLUE, GREEN, ORANGE = '#172b45', '#087eaa', '#177d60', '#cf6b19'

def font(size, bold=False):
    name = 'arialbd.ttf' if bold else 'arial.ttf'
    return ImageFont.truetype(str(Path('C:/Windows/Fonts') / name), size)

def text(x, y, s, size=22, color=INK, bold=False, anchor=None):
    d.text((x, y), s, font=font(size, bold), fill=color, anchor=anchor)

def line(points, color=INK, width=4):
    d.line(points, fill=color, width=width, joint='curve')

def node(x, y, color=INK):
    d.ellipse((x-6, y-6, x+6, y+6), fill=color)

def resistor(x1, y1, x2, y2, label):
    vertical = x1 == x2
    if vertical:
        cy = (y1+y2)//2
        line([(x1,y1),(x1,cy-26)])
        line([(x1,cy+26),(x1,y2)])
        d.rounded_rectangle((x1-13,cy-26,x1+13,cy+26), radius=6, fill='#f3d8a6', outline=INK, width=2)
        for yy, col in [(cy-15,'#d6ac00'),(cy-5,'#7f43a9'),(cy+5,'#d97226'),(cy+17,'#b7963c')]:
            line([(x1-11,yy),(x1+11,yy)],col,4)
        text(x1+23,cy-13,label,21)
    else:
        cx = (x1+x2)//2
        line([(x1,y1),(cx-38,y1)])
        line([(cx+38,y1),(x2,y1)])
        d.rounded_rectangle((cx-38,y1-13,cx+38,y1+13), radius=7, fill='#f3d8a6', outline=INK, width=2)
        text(cx,y1-49,label,22,anchor='mt')

text(55,35,'Your three setups: suggested physical positions',38,bold=True)
text(55,90,'Top view. A placement example, not a photograph of your wiring. USB and adapter unplugged.',24)
d.rounded_rectangle((45,155,800,1005),radius=20,fill='white',outline='#d5deea',width=2)
d.rounded_rectangle((960,155,1755,1005),radius=20,fill='white',outline='#d5deea',width=2)
text(75,180,'1  ESP32 + signal conditioner',29,bold=True)
text(75,224,'Keep this unit separate from the adapter circuit.',20)

# ESP32 and its existing conditioner: the perfboard shape is illustrative.
d.rounded_rectangle((95,305,300,510),radius=10,fill='#223945',outline=INK,width=2)
text(197,355,'ESP32',27,'white',True,'mm')
text(112,402,'GPIO25 / D25',19,'white')
text(112,468,'GND',19,'white')
for xx in range(113,290,22):
    d.rectangle((xx,296,xx+7,305),fill='#929ba5')
    d.rectangle((xx,510,xx+7,519),fill='#929ba5')
d.rounded_rectangle((335,285,750,595),radius=10,fill='#fff9eb',outline='#d7c99f',width=2)
for xx in range(353,740,23):
    for yy in range(304,585,23):
        d.ellipse((xx-2,yy-2,xx+2,yy+2),fill='#dfd4ba')

line([(300,415),(320,415),(320,365),(390,365)],BLUE)
line([(390,340),(390,390)],BLUE,5)
line([(406,340),(406,390)],BLUE,5)
line([(406,365),(465,365)],BLUE)
text(399,305,'220 nF',21,anchor='mt')
resistor(465,365,615,365,'33 kΩ')
line([(615,365),(690,365)],BLUE)
node(690,365,BLUE)
text(690,322,'B / OUT',21,BLUE,True,anchor='mt')
line([(690,365),(690,430)],BLUE)
# Separate body style avoids implying the same resistor bands as the 47 k parts.
d.rounded_rectangle((678,430,702,485),radius=5,fill='#f3d8a6',outline=INK,width=2)
text(655,448,'10 kΩ',21,anchor='rm')
line([(690,485),(690,550),(300,550),(300,480)],GREEN)
node(690,550,GREEN)
text(690,568,'C / ESP GND',20,GREEN,True,anchor='mt')
node(320,365,BLUE)
text(320,330,'A',21,BLUE,True,anchor='mt')
text(75,643,'OUT stays disconnected from the amp for now.',22,bold=True)
text(75,687,'This circuit prepares the test signal.',22)
text(75,722,'Its capacitor is not the IC supply capacitor.',22)
text(75,802,'Spare 220 nF capacitor:',23,bold=True)
text(75,842,'keep aside for the next supply-wiring step.',22)
text(75,882,'Confirm its voltage rating before powering.',22)
text(75,948,'No adapter connection to this unit yet.',22,ORANGE,True)

# Breadboard positions: A-E are joined within each row, F-J separately.
text(985,180,'2  Divider above     3  TL084 below',27,bold=True)
cols = {c:x for c,x in zip('ABCDEFGHIJ',[1070,1125,1180,1235,1290,1440,1495,1550,1605,1660])}
def yy(row): return 260 + (row-1)*30
for c,x in cols.items(): text(x,231,c,18,anchor='mm')
d.rounded_rectangle((1040,244,1690,945),radius=12,fill='#f1f0eb',outline='#b8bfcb',width=2)
d.rectangle((1308,251,1422,938),fill='#d9dce2')
for r in range(1,23):
    y=yy(r)
    text(1025,y,str(r),15,anchor='rm')
    for c,x in cols.items():
        d.ellipse((x-4,y-4,x+4,y+4),fill='#89939f')
for r,col in [(2,ORANGE),(5,BLUE),(8,GREEN),(13,BLUE),(14,BLUE),(15,BLUE)]:
    y=yy(r)
    line([(cols['A'],y),(cols['E'],y)],'#a9bdca',2)
    for c in 'ABCDE':
        x=cols[c]; d.ellipse((x-4,y-4,x+4,y+4),fill=col)

resistor(cols['B'],yy(2),cols['B'],yy(5),'47 kΩ')
resistor(cols['D'],yy(5),cols['D'],yy(8),'47 kΩ')
line([(985,yy(2)),(cols['A'],yy(2))],ORANGE)
text(815,yy(2)-13,'Adapter +',18,ORANGE,True)
line([(985,yy(8)),(cols['A'],yy(8))],GREEN)
text(815,yy(8)-13,'Adapter − / GND',17,GREEN,True)
text(1460,315,'Matched pair',21,bold=True)
text(1460,350,'43.8 kΩ / ~44 kΩ',18)
text(1460,385,'as measured',18)
text(1460,252,'POWER OFF',18,ORANGE,True)

# VMID jumper to the same five-hole row as pin 3.
line([(cols['E'],yy(5)),(1008,yy(5)),(1008,yy(15)),(cols['A'],yy(15))],BLUE,5)
node(cols['E'],yy(5),BLUE)
text(1015,yy(5)+16,'VMID',18,BLUE,True)

# DIP-14, spanning the middle gap, pin 1 upper left.
top, bottom = yy(13)-22, yy(19)+22
d.rounded_rectangle((1320,top,1410,bottom),radius=7,fill='#253342',outline=INK,width=2)
d.ellipse((1348,top-9,1382,top+14),fill='#d9dce2')
d.ellipse((1330,top+18,1337,top+25),fill='#e8edf2')
for i in range(7):
    y=yy(13+i)
    line([(1290,y),(1320,y)],'#8b949d',5)
    line([(1410,y),(1440,y)],'#8b949d',5)
    text(1328,y,str(i+1),14,'white',anchor='lm')
    text(1402,y,str(14-i),14,'white',anchor='rm')
label=Image.new('RGBA',(150,30),(0,0,0,0))
ld=ImageDraw.Draw(label); ld.text((5,1),'TL084CN',font=font(22,True),fill='white')
label=label.rotate(90,expand=True)
im.paste(label,(1350,top+38),label)

# Feedback link: pin 1 row to pin 2 row. VREF output is the pin-1 row.
line([(cols['C'],yy(13)),(cols['C'],yy(14))],BLUE,6)
node(cols['C'],yy(13),BLUE); node(cols['C'],yy(14),BLUE)
text(1157,(yy(13)+yy(14))//2,'1 ↔ 2',17,BLUE,True,anchor='rm')
line([(cols['A'],yy(13)),(1050,yy(13))],BLUE,5)
text(1080,yy(13)-26,'VREF output',18,BLUE,True)
text(1460,yy(13)-10,'Notch at top',19,bold=True)
text(1460,yy(15)-5,'Chip straddles',19)
text(1460,yy(15)+23,'the centre gap',19)
text(1080,872,'Pins 4 and 11: not wired yet.',22,ORANGE,True)
text(1080,912,'Do not apply power at this step.',22,ORANGE,True)

text(55,1032,'Breadboard rule: A–E connect across each numbered row. F–J connect separately. The centre gap separates them.',23)
text(55,1078,'If your board looks different, follow the same pin connections; the numbered rows here are only a placement example.',21)
text(55,1120,'Only U1A signal links are shown for the amp IC. Supply wiring and other sections are still pending.',21)
im.save(OUT)
print(OUT)
