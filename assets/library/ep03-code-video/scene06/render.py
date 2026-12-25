from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import math,subprocess,random
R=Path(__file__).resolve().parent
ff='D:/geshi/FormatFactory/ffmpeg.exe';voice='D:/剪映/12月25日/12月25日.mp3'
ink='#080d19';panel='#101b2e';edge='#273953';white='#eff6ff';gray='#98adc5';mint='#7de1bd';blue='#68b6ff';gold='#ffb456';pink='#cea7ff'
@lru_cache(None)
def font(n,k):return ImageFont.truetype('C:/Windows/Fonts/'+['msyhbd.ttc','consola.ttf','msyh.ttc','consolab.ttf'][k],n)
def txt(x,y,s,n=20,c=white,k=0,a='lm'):d.text((round(x),round(y)),s,font=font(n,k),fill=c,anchor=a)
def box(x,y,w,h,c,r=8,o=None):d.rounded_rectangle((round(x),round(y),round(x+w),round(y+h)),r,fill=c,outline=o)
def e(t,a,b):return .5-.5*math.cos(math.pi*max(0,min(1,(t-a)/(b-a))))
subs=[(0,1.53,'不会编程也没关系，'),(1.70,4.36,'把文案和想要的画面告诉 AI，'),(4.57,6.38,'让它写代码生成，'),(6.53,8.63,'你看结果、改要求即可。'),(9.26,10.51,'我是肥波，关注我，'),(10.53,11.93,'咱们下期见。')]
rng=random.Random(37);drops=[(rng.random(),rng.random(),rng.random()) for i in range(1000)]
def rain(t,w,h):
 pic=Image.new('RGB',(w,h),'#091727');p=ImageDraw.Draw(pic);factor=w/365
 for i,(x,y,z) in enumerate(drops,1):
  if i==37:continue
  xx=x*w;yy=((y+(t-6)*(.32+.55*z))%1)*h
  p.line((xx,yy,xx-1,yy+(2+9*z)*factor),fill=(int(22+48*z),int(52+80*z),int(77+120*z)),width=1+int(z*factor*.7))
 cx=w*.49;cy=h*(.15+.17*min(2.1,max(0,t-6.05)));rad=round(12*factor)
 p.polygon([(cx,cy-rad*2),(cx-rad,cy),(cx+rad,cy)],fill='#ff394b');p.ellipse((cx-rad,cy-rad*.65,cx+rad,cy+rad),fill='#ff394b');p.ellipse((cx-rad*.6,cy-rad*.5,cx-rad*.2,cy),fill='white')
 rr=rad*1.85;p.ellipse((cx-rr,cy-rr-3,cx+rr,cy+rr-3),outline='#ffb5b5',width=2);p.text((cx+rr+9,cy-3),'#37',font=font(22,3),anchor='lm',fill=white)
 return pic

def frame(t):
 global d
 im=Image.new('RGB',(1280,720),ink);d=ImageDraw.Draw(im);box(0,0,1280,40,'#111c2d',0)
 for i,c in enumerate(('#ff7364','#ffc256','#52dc99')):box(20+i*18,15,10,10,c,5)
 txt(112,21,'compare.py',16,gray,1);txt(252,21,'render.py',17,white,1);box(238,38,128,2,blue,0);txt(1242,21,'Python  /  30 fps',16,gray,1,'rm')
 for i,(x,w,label,at) in enumerate([(26,345,'文案',0),(421,389,'代码',4.12),(860,394,'成片',5.64)]):
  u=e(t,at,at+.32);y=round(102-23*e(t,i*.12,i*.12+.55));box(x,y,w,508,panel,14,blue if u>.6 else edge);txt(x+21,y+35,f'0{i+1}',19,mint if u>.6 else gray,3);txt(x+59,y+34,label,23,white);box(x+15,y+67,w-30,1,edge,0)
  if i<2:
   c=blue if t>at and t>[4.08,5.64][i] else edge;xx=x+w+11;d.line((xx,330,xx+27,330),fill=c,width=3);d.polygon([(xx+27,330),(xx+17,323),(xx+17,337)],fill=c)
   for start in ([3.86,7.49] if i==0 else [5.56,7.95]):
    if start<t<start+.36:box(xx-4+27*e(t,start,start+.36),326,8,8,gold,4)
 box(42,174,313,150,'#0a1323',10,edge);txt(59,199,'画面要求',16,gray,2)
 for j,(s,start) in enumerate([('做一场雨。',.46),('把第 37 滴改成红色。',1.78)]):
  n=min(len(s),int(max(0,t-start)*7));y=242+j*43;txt(59,y,s[:n],24,white)
  if start<=t<start+len(s)/7+.15:box(63+font(24,0).getlength(s[:n]),y-13,2,26,mint,0)
 if t>6.62:
  u=e(t,6.62,6.98);box(42,351,313,106*u,'#183449',9)
  if u>.85:txt(59,376,'追加要求',16,mint);txt(59,420,'让它停在半空。'[:int(max(0,t-6.9)*12)],24,white)
 push=e(t,3.67,3.83)-e(t,3.83,4.03)+e(t,7.34,7.5)-e(t,7.5,7.7)
 box(42,505+4*push,313,57,'#2665a7' if push<.5 else '#17497e',9);txt(198,533+4*push,'更新预览' if t>6.6 else '生成代码',21,white,0,'mm')
 rows=[('for n in range(1, 1001):',pink),('    drop = rain[n]',white),('    drop.fall()',blue),('',white),('    if n == 37:',gold),('        drop.red()',mint),('        drop.pause()',mint)]
 for j,(s,color) in enumerate(rows):
  y=194+43*j;start=4.12+j*.243 if j<6 else 7.62;txt(438,y,str(j+1).zfill(2),16,gray,1)
  if t>=start:
   if (j==6 or (j==5 and t<7.62)):box(470,y-18,316,36,'#223a59',4)
   txt(478,y,s[:int((t-start)*71)],20,color,1)
 box(437,506,357,55,'#080f1e',7);txt(452,534,'$ python render.py' if t>5.4 else '$ _',19,mint,1)
 zoom=e(t,8.62,9.53);x=round(874-848*zoom);y=round(165-99*zoom);w=round(365+863*zoom);h=round(357+170*zoom)
 if t<5.7:
  box(874,165,365,357,ink,8);txt(1057,343,'等待渲染',20,gray,2,'mm')
 else:
  pic=rain(t,w,h);u=e(t,5.7,6.21);im.paste(pic.crop((0,0,round(u*w),h)),(x,y))
 if zoom<.01:txt(879,552,'output.mp4',17,gray,1);txt(1230,552,'v2' if t>=8.15 else 'v1',17,mint,1,'rm')
 if zoom>.97:
  box(49,88,180,40,ink,7,edge);txt(139,108,'▶   output.mp4',17,white,3,'mm')
  box(48,570,1184,4,edge,2);box(48,570,1184*e(t,9.38,12.57),4,mint,2)
 # Keep captions and editor chrome fixed while following the active pane.
 z=1+.21*e(t,.15,1.55)+.08*e(t,1.35,3.53)-.29*e(t,4.6,6.23)
 focus=32+610*e(t,3.57,4.49)+594*e(t,4.48,5.83)
 if z>1:
  width=1280/z;height=570/z;left=focus*(1-1/z);top=51+(570-height)*(.28+.48*e(t,1.6,3.85))
  im.paste(im.resize((1280,570),Image.Resampling.BICUBIC,box=(left,top,left+width,top+height)),(0,51));d=ImageDraw.Draw(im)
 for a,b,s in subs:
  if a<=t<b:
   width=font(30,0).getlength(s)+58;box(640-width/2,634,width,56,'#03080f',14,edge);txt(640,661,s,30,white,0,'mm')
 return im
if __name__=='__main__':
 def st(t):return ('00:00:%06.3f'%t).replace('.',',')
 (R/'S06.srt').write_text('\n\n'.join(f'{i}\n{st(a)} --> {st(b)}\n{s}' for i,(a,b,s) in enumerate(subs,1)),encoding='utf-8-sig')
 p=subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','30','-i','-','-ss','54.243','-i',voice,'-map','0:v','-map','1:a','-af','volume=13dB','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(R/'EP03_S06.mp4')],stdin=subprocess.PIPE)
 for i in range(383):
  im=frame(i/30);p.stdin.write(im.tobytes())
  if i in (200,253,315):im.save(R/f'frame{i}.png')
 p.stdin.close();assert p.wait()==0
