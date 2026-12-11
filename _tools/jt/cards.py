import sys, qrcode, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
J='/private/tmp/claude-501/s/532170850389/scratchpad/jt'
OUT='/Users/valentina/Music/HOWLING-MOON-MASTERS/FAFO-JT/NOBODYS-SAFE-ARTWORK/2-SCRUBBED-CLEAN (safe to edit)'
URL='https://howlingmoonmusic.com/songs/nobodys-safe'
F='/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'
GOLD=(26,255,240); WHITE=(255,255,255)
def font(n): return ImageFont.truetype(F,n)
def decode(path):
    img=cv2.imread(path); d=cv2.QRCodeDetector()
    for im in (img, cv2.resize(img,None,fx=2,fy=2)):
        v,_,_=d.detectAndDecode(im)
        if v: return v
    return None
# --- branded QR (label logo) ---
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=14,border=4); q.add_data(URL); q.make(fit=True)
im=q.make_image(fill_color='black',back_color='white').convert('RGBA'); W=im.width
d=int(W*.24); logo=Image.open(J+'/jt-logo.png').convert('RGBA').resize((d,d),Image.LANCZOS)
m=Image.new('L',(d,d),0); ImageDraw.Draw(m).ellipse((0,0,d-1,d-1),fill=255); logo.putalpha(m)
ring=int(d*1.16); b=Image.new('RGBA',(ring,ring),(0,0,0,0)); ImageDraw.Draw(b).ellipse((0,0,ring-1,ring-1),fill=(255,255,255,255)); b.alpha_composite(logo,((ring-d)//2,(ring-d)//2))
im.alpha_composite(b,((W-ring)//2,(W-ring)//2)); qr=im.convert('RGB')
qp=f'{OUT}/NOBODYS-SAFE_qr-song-page_branded.png'; qr.save(qp)
assert decode(qp)==URL, decode(qp)
def center(dr,y,text,f,fill):
    w=dr.textlength(text,font=f); dr.text(((1080-w)/2,y),text,font=f,fill=fill)
lg=Image.open(J+'/jt-logo.png').convert('RGBA').resize((440,440),Image.LANCZOS)
# --- disclaimer card ---
c=Image.new('RGB',(1080,1920),'black'); c.paste(lg,(320,150),lg); dr=ImageDraw.Draw(c)
center(dr,640,'DISCLAIMER:',font(78),GOLD)
y=760
for line in ['Any resemblance to actual persons, events,','rumors, arrests, witch hunts, public','celebrations, or people unusually invested','in someone else’s downfall is purely','coincidental.']:
    center(dr,y,line,font(56),WHITE); y+=70
y+=50
for line in ['If you hear NOBODY’S SAFE and think,','“Wait… is this about us?”','Interesting.']:
    center(dr,y,line,font(60),WHITE); y+=76
center(dr,y+20,'But entirely coincidental.',font(66),GOLD)
dp=f'{OUT}/NOBODYS-SAFE_disclaimer-card_1080x1920.png'; c.save(dp)
# --- QR end card ---
e=Image.new('RGB',(1080,1920),'black'); dr=ImageDraw.Draw(e)
cov=Image.open(J+'/nobodys-safe-cover-1200.jpg').convert('RGB').resize((620,620),Image.LANCZOS); e.paste(cov,(230,170))
center(dr,830,'NOBODY’S SAFE',font(120),WHITE); center(dr,960,'EL JEFE TRIBAL',font(64),GOLD)
qs=qr.resize((560,560),Image.NEAREST); pan=Image.new('RGB',(600,600),'white'); pan.paste(qs,(20,20)); e.paste(pan,(240,1080))
center(dr,1710,'SCAN TO LISTEN',font(80),WHITE); center(dr,1800,'howlingmoonmusic.com',font(52),GOLD)
ep=f'{OUT}/NOBODYS-SAFE_qr-end-card_1080x1920.png'; e.save(ep)
print('end card decodes:',decode(ep)==URL, '| qr decodes:', decode(qp)==URL)
