from PIL import Image, ImageDraw, ImageFont
src = r'C:\Users\Pablo\AppData\Local\Temp\claude\1b3060368dd70de7\5eaa3c5e-0599-4df9-baea-3c8fdadef524\images\1.jpg'
im = Image.open(src).convert('RGB').crop((60,440,600,780)).resize((1620,1020), 3)
d = ImageDraw.Draw(im)
font = ImageFont.truetype('arialbd.ttf', 28)
def P(x, y): return ((x-60)*3, (y-440)*3)
col = lambda n: 130 + (n-1)*15.0
ROW = dict(a=570, b=584, c=599, d=613, e=627)
def hole(n, r): return P(col(n), ROW[r])
def wire(pts, color, w=11):
    d.line(pts, fill='white', width=w+6, joint='curve')
    d.line(pts, fill=color, width=w, joint='curve')
    for x, y in (pts[0], pts[-1]):
        d.ellipse((x-9, y-9, x+9, y+9), fill=color, outline='white', width=3)
def label(xy, text, bg, fg='white'):
    box = d.textbbox(xy, text, font=font, anchor='mm')
    d.rounded_rectangle((box[0]-10, box[1]-8, box[2]+10, box[3]+8), 8, fill=bg)
    d.text(xy, text, font=font, fill=fg, anchor='mm')

leds = [(1,'Pin 2','#e0262b'), (8,'Pin 3','#14933f'), (15,'Pin 4','#1c6fe0'), (22,'Pin 5','#f2c200')]
for (start, pin, color), railx in zip(leds, [195, 283, 403, 492]):
    r, lng, sht = start, start+3, start+4
    wire([hole(sht,'a'), P(railx, 513)], '#222222')
    a, b = hole(r,'c'), hole(lng,'c')
    wire([a, b], '#8a8a8a', 5)
    d.rounded_rectangle((a[0]+28, a[1]-15, b[0]-28, b[1]+15), 9, fill='#e8c58a', outline='#5a3a10', width=3)
    for i, c in enumerate(['#c0201c', '#c0201c', '#6b3e1e']):
        x = a[0]+44+i*17
        d.rectangle((x, a[1]-14, x+7, a[1]+14), fill=c)
    p, q = hole(lng,'d'), hole(sht,'d')
    wire([p, q], '#8a8a8a', 5)
    cx, cy = (p[0]+q[0])/2, p[1]
    d.ellipse((cx-27, cy-27, cx+27, cy+27), fill=color, outline='white', width=4)
    d.text((cx-12, cy), '+', font=font, fill='white', anchor='mm')
    d.text((cx+13, cy), '-', font=font, fill='white', anchor='mm')
    s = hole(r,'e'); end = (s[0], P(0,690)[1])
    wire([s, end], '#e8721c')
    label((end[0], end[1]+30), pin, '#b4520a')
    for n in (r, lng, sht):
        x = hole(n,'a')[0]
        label((x + (-14 if n==lng else 14 if n==sht else 0), P(0,555)[1]), str(n), '#000000')

g = P(137, 513)
wire([g, P(137, 462)], '#222222')
label((P(137,452)[0]+110, P(0,452)[1]), 'Al GND del Arduino', '#222222')
for r, y in ROW.items():
    label((P(88,0)[0], P(0,y)[1]) if False else (30, P(0,y)[1]), r.upper(), '#555555') if False else None
im.save('esquema_leds_protoboard.png')
