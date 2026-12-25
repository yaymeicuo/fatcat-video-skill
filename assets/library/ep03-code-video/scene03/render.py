from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance,ImageFilter
from functools import lru_cache
import math,random,subprocess
R=Path(__file__).resolve().parent
ff='D:/geshi/FormatFactory/ffmpeg.exe'; voice='D:/剪映/12月25日/12月25日.mp3'
photo=Image.open(R.parents[1]/'ep03_static/raw/rain_real.png').convert('RGB')
A=ImageOps.fit(photo,(946,535)).filter(ImageFilter.GaussianBlur(1.2))
B=ImageOps.mirror(ImageOps.fit(photo,(1190,674))).crop((45,75,991,610)).filter(ImageFilter.GaussianBlur(1.5))
B=Image.blend(B,Image.new('RGB',B.size,'#653618'),.19)
white='#eff6ff';blue='#68b6ff';green='#7de1bd';orange='#ffb456';gray='#98adc5';ink='#080d19';panel='#101b2e';edge='#273953'
@lru_cache(None)
def f(n,k=0):return ImageFont.truetype('C:/Windows/Fonts/'+['msyhbd.ttc','consola.ttf','msyh.ttc'][k],n)
def txt(x,y,s,n=20,c=white,k=0,a='lm'):d.text((x,y),s,font=f(n,k),fill=c,anchor=a,stroke_width=1 if n>24 else 0,stroke_fill=c)
def box(x,y,w,h,c,r=9,o=None):d.rounded_rectangle((x,y,x+w,y+h),r,c,outline=o)
def ease(t,a,b):return .5-.5*math.cos(math.pi*min(1,max(0,(t-a)/(b-a))))
def mix(a,b,u):return a+(b-a)*u
rng=random.Random(37)
rains=[[(rng.random(),rng.random(),rng.uniform(.3,1),rng.uniform(.65,1.2)) for _ in range(n)] for n in (480,780)]
def rain(t,j):
 bg=[A,B][j];x=round(18+14*math.sin(t*.45));y=round(14+10*math.cos(t*.46));im=bg.crop((x,y,x+898,y+504));p=ImageDraw.Draw(im,'RGBA')
 for xx,yy,z,v in rains[j]:
  a=(xx*960+t*(-95 if j==0 else 125)*z)%960-30;b=(yy*570+t*(430 if not j else 550)*v*z)%570-38
  p.line((a,b,a+(-5 if not j else 9)*z,b+z*26),(195,226,255,int(120*z)),1+(z>.87))
 for i in range(25):
  u=(t*1.8+i*.717)%1;cx=(i*139+55+j*97)%900;cy=401+i*23%106
  p.ellipse((cx-17*u,cy-3*u,cx+17*u,cy+3*u),outline=(211,240,255,int(100*(1-u))))
 return im
subs=[(0,1.38,'比如生成一场雨。'),(1.56,3.06,'AI 生成视频里，'),(3.21,4.96,'你想只改其中一个雨滴，'),(4.99,7.32,'让它变大、变红、停在半空——'),(7.44,8.4,'对不起，'),(8.53,9.67,'整段重抽，'),(9.78,11.47,'抽完雨全变了。')]
def frame(t):
 global d
 im=Image.new('RGB',(1280,720),ink);d=ImageDraw.Draw(im);box(0,0,1280,40,'#111c2d',0)
 for i,c in enumerate(('#ff7364','#ffc256','#52dc99')):box(20+i*18,15,10,10,c,5)
 txt(112,20,'video.py',17,white,1);box(96,38,130,2,blue,0);txt(250,20,'rain.py',16,gray,1);txt(1242,20,'Python  /  30 fps',16,gray,1,'rm')
 box(24,60,300,548,panel,12,edge);txt(45,87,'生成设置',18);txt(303,87,'演示',15,gray,2,'rm');box(25,110,298,1,edge,0)
 txt(46,143,'prompt',18,blue,1);txt(46,180,'雨夜，街灯，湿漉漉的路面',18);txt(46,216,'seed',18,blue,1);txt(110,216,'=  0842' if t<8.72 else '=  6137',18,green,1)
 box(44,250,258,1,edge,0)
 txt(46,283,'想改的地方',18,gray,2)
 for i,(at,label) in enumerate([(3.28,'只改这一滴'),(4.98,'放大'),(5.64,'变红'),(6.39,'停在半空')]):
  u=ease(t,at,at+.26);y=327+i*43
  if u>0:box(46,y-5,10,10,orange if t<8.72 else gray,5);txt(70+int(16*(1-u)),y,label,21,white if t<8.72 else gray)
 down=ease(t,8.48,8.62)-ease(t,8.64,8.78);box(46,522+down*4,255,57,'#285e93' if down>.3 else '#276ec0',10);txt(174,550+down*4,'整段重抽',22,white,0,'mm')
 box(339,60,917,548,panel,12,edge);txt(360,86,'文生视频  /  重抽示意',18);txt(1235,86,'PREVIEW',16,green,1,'rm')
 x0,y0=349,101;pic=rain(t,0);u=ease(t,8.66,9.14);split=ease(t,9.52,10.16)-ease(t,11.28,11.84)
 if u:
  new=rain(t,1);cut=round(898*(1-u+.5*split));pic.paste(new.crop((cut,0,898,504)),(cut,0))
 im.paste(pic,(x0,y0));d=ImageDraw.Draw(im)
 if 0<u<1 or split>0:
  X=x0+cut;box(X-2,y0,4,502,white,1)
 if split>.5:
  for px,s in [(370,'重抽前'),(1132,'重抽后')]:box(px,119,96,39,ink);txt(px+48,138,s,18,white,0,'mm')
 x=868-35*ease(t,2.49,4.91);y=169+162*ease(t,2.49,4.91)+48*ease(t,4.91,6.55)
 if 2.49<t<8.65:
  U=ease(t,2.49,2.95);r=U*(7+19*ease(t,4.98,5.54));p=ImageDraw.Draw(im,'RGBA');col='#ff454f' if t>5.65 else '#c4ebff'
  if r>1:
   p.polygon([(x,y-r*1.65),(x-r*.93,y-r*.1),(x+r*.93,y-r*.1)],fill=col);p.ellipse((x-r,y-r*.64,x+r,y+r*1.22),fill=col);p.ellipse((x-r*.62,y-r*.31,x-r*.26,y+r*.26),fill='white')
  q=74-21*ease(t,3.1,3.74);p.arc((x-q,y-q,x+q,y+q),-90,-90+360*ease(t,3,3.65),fill='white',width=3)
  if t>3.63:
   p.line((x+43,y-28,x+90,y-70,x+112,y-70),fill='white',width=2);box(x+111,y-91,126,42,ink,8);txt(x+174,y-70,'修改预想',19,white,0,'mm')
 if t>2.45 and t<9.35:
  w=ease(t,7.46,8.47);cx=mix(1060-180*ease(t,2.46,3.47),208,w);cy=mix(y+34,548+down*4,w)
  d.polygon([(cx,cy),(cx+6,29+cy),(cx+12,cy+20),(cx+20,cy+33),(cx+26,cy+29),(cx+18,cy+16),(cx+30,cy+15)],fill=white,outline=ink,width=2)
 if t>11.23:
  z=ease(t,11.23,11.87);box(238,38,round(108*z),2,blue,0);txt(250,20,'rain.py',16,white,1)
 for a,b,s in subs:
  if a<=t<b:
   w=f(30).getlength(s)+58;box(640-w/2,634,w,56,'#03080f',14,edge);txt(640,661,s,30,white,0,'mm')
 return im
if __name__=='__main__':
 def st(t):return ('00:00:%06.3f'%t).replace('.',',')
 (R/'S03.srt').write_text('\n\n'.join(f'{i}\n{st(a)} --> {st(b)}\n{s}' for i,(a,b,s) in enumerate(subs,1)),encoding='utf-8-sig')
 cmd=[ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','30','-i','-','-ss','20.433','-t','11.880','-i',voice,'-map','0:v','-map','1:a','-af','volume=13dB','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(R/'EP03_S03.mp4')]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(357):p.stdin.write(frame(i/30).tobytes())
 p.stdin.close();assert p.wait()==0
