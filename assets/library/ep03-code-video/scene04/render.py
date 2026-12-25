from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import numpy as np, math, subprocess,json
R=Path(__file__).resolve().parent
FF='D:/geshi/FormatFactory/ffmpeg.exe'; voice='D:/剪映/12月25日/12月25日.mp3'
N=283; W,H=1280,720; X,Y=448,111; w,h=795,484
ink='#080d19'; panel='#101b2e'; edge='#273953'; white='#eff6ff'; gray='#98adc5'; mint='#7de1bd'; blue='#68b6ff'; gold='#ffb456'; pink='#cea7ff'
@lru_cache(None)
def font(n,k=0):return ImageFont.truetype('C:/Windows/Fonts/'+['msyhbd.ttc','consola.ttf','msyh.ttc','consolab.ttf'][k],n)
def text(d,x,y,s,n=20,c=white,k=0,a='lm'):d.text((round(x),round(y)),s,font=font(n,k),fill=c,anchor=a)
def box(d,x,y,b,l,c,r=8,o=None):d.rounded_rectangle((x,y,x+b,y+l),r,fill=c,outline=o)
def e(t,a,b):return .5-.5*math.cos(math.pi*min(1,max(0,(t-a)/(b-a))))
subs=[(0,.91,'代码做雨，'),(.96,2.31,'每一滴都有编号。'),(2.42,4.15,'你说第 37 滴变红，'),(4.25,5.71,'它就只变那一滴，'),(5.88,8.61,'其他 999 滴一动不动。')]
rng=np.random.default_rng(3737); ids=np.arange(1,1001);i=36
baseX=rng.uniform(1,w-2,1000); baseY=rng.uniform(0,h+30,1000); speed=rng.uniform(110,355,1000); depth=rng.random(1000)
baseX[i]=407;speed[i]=49;baseY[i]=(243+15-speed[i]*3.85)%(h+30);depth[i]=1
for k,x in [(6,115),(19,266),(150,648),(684,550),(928,71),(998,716)]:baseX[k]=x
# One deterministic timeline. Only the row with public ID 37 is overridden.
def state(t,edit):
 y=(baseY+t*speed)%(h+30)-15; z=np.ones(1000);red=np.zeros(1000)
 if edit:
  q=e(t,3.35,3.95);z[i]=1+3.5*q;red[i]=e(t,3.35,3.64)
  if t>3.6:
   dt=min(.5,t-3.6);y[i]=(baseY[i]+speed[i]*(3.6+dt-dt*dt))%(h+30)-15
 return np.column_stack((ids,baseX,y,z,red))
yy,xx=np.mgrid[:h,:w];v=np.exp(-((xx-410)/335)**2-((yy-245)/270)**2);sky=Image.fromarray(np.stack([7+5*v,15+23*v,29+41*v],axis=-1).astype('uint8'));p=ImageDraw.Draw(sky)
for x in range(7,w,39):
 for y in range(10,h,39):p.point((x,y),'#33516f')
colors=[(int(32+95*r),int(61+125*r),int(92+140*r)) for r in depth];order=np.argsort(depth)
def field(t,st):
 im=sky.copy();d=ImageDraw.Draw(im)
 for j in order:
  if j==i:continue
  x,y=st[j,1:3];d.line((x,y-3-15*depth[j],x,y),fill=colors[j],width=1+int(depth[j]>.95))
 if t>.72:
  for j in (6,19,150,684,928,998):
   x,y=st[j,1:3];u=e(t,.72+j*.00036,1.24+j*.00036)
   if u and 19<y<h-19:
    box(d,x-8,y-15,58,28,ink,5,edge);text(d,x-2,y,f'#{j+1}',15,blue,1)
 return im
def drop(im,row,ring=0):
 _,x,y,z,r=row;x=int(x);y=int(y);rad=round(z*5);col=tuple(int(a+(b-a)*r) for a,b in zip((173,225,255),(255,52,71)))
 if r:
  light=Image.new('RGBA',im.size);ImageDraw.Draw(light).ellipse((x-34,y-34,x+34,y+34),fill=(255,18,40,85));im.paste(light.filter(ImageFilter.GaussianBlur(19)),(0,0),light.filter(ImageFilter.GaussianBlur(19)))
 d=ImageDraw.Draw(im);d.polygon([(x,y-2*rad),(x-rad,y),(x+rad,y)],fill=col);d.ellipse((x-rad,y-rad*.69,x+rad,y+rad),fill=col);d.ellipse((x-rad*.56,y-rad*.54,x-rad*.25,y-rad*.02),fill=white)
 if ring:
  rr=round(70-22*ring);d.arc((x-rr,y-rr,x+rr,y+rr),-90,-90+359*ring,fill=white,width=2)
  d.line((x+36,y-32,x+72,y-65,x+99,y-65),fill=white,width=2);box(d,x+99,y-86,82,43,ink,7,col);text(d,x+140,y-65,'#37',24,white,3,'mm')
def frame(t,a,b):
 im=Image.new('RGB',(W,H),ink);d=ImageDraw.Draw(im);box(d,0,0,W,40,'#111c2d',0)
 for j,c in enumerate(('#ff7364','#ffc256','#52dc99')):box(d,20+j*18,15,10,10,c,5)
 text(d,112,20,'video.py',17,gray,1);text(d,250,20,'rain.py',17,white,1);box(d,238,38,108,2,blue,0);text(d,1242,20,'Python  /  30 fps',16,gray,1,'rm')
 box(d,24,60,398,548,panel,12,edge);box(d,436,60,819,548,panel,12,edge);text(d,44,86,'rain.py',19,white,3);text(d,402,86,'●  已保存',14,mint,2,'rm');box(d,25,110,396,1,edge,0);text(d,X+8,86,'实时预览',19);text(d,1227,86,'1,000 DROPS',16,mint,3,'rm')
 rows=[('for n in range(1, 1001):',pink),('    drop = rain[n]',white),('    drop.fall()',blue),('',white),('    if n == 37:',gold),('        drop.color = "red"',mint),('        drop.scale = 4.5',mint),('        drop.pause()',mint)]
 active=151+37*(e(t,.45,1.3)+3*e(t,2.05,2.6)+e(t,3.13,3.45)+e(t,3.48,3.8)+e(t,3.8,4.14));box(d,33,active-16,377,33,'#1c3759',5);box(d,33,active-16,3,33,blue,0)
 for j,(s,c) in enumerate(rows):
  y=151+j*37;text(d,48,y,'%02d'%(j+1),15,gray,1);u=round(max(0,t-(j*.24 if j<4 else 2.02+(j-4)*.35))*46);text(d,87,y,s[:u],20,c,1)
 box(d,41,453,364,135,'#081221',10,edge);text(d,58,480,'同帧对照',16,gray);num=int(np.count_nonzero(np.any(a!=b,axis=1)));text(d,58,524,'改动',17,white);text(d,125,523,str(num),32,gold,3);text(d,217,524,'未改动',17,white);text(d,302,523,str(1000-num),30,mint,3)
 text(d,58,564,'ID  0001 — 1000' if not num else '仅 #37 改变，其他轨迹不变',17,mint,2)
 main=field(t,b);original=main.copy();drop(main,b[i],e(t,1.89,2.43));drop(original,a[i]);p=e(t,5.63,6.28)-e(t,8.31,8.93)
 if p>0:
  # Matched crops at native scale, identical surrounding rain in both panes.
  shift=int(200*p);both=Image.new('RGB',(w,h));both.paste(main,(-shift,0));both.paste(original.crop((shift,0,3*shift,h)),(w-shift*2,0));D=ImageDraw.Draw(both);cut=w-shift*2;D.line((cut,0,cut,h),fill=blue,width=3)
  if p>.9:
   for x,s in [(18,'修改后'),(cut+18,'原轨迹')]:box(D,x,18,97,36,ink,6,edge);text(D,x+48,36,s,17,white,0,'mm')
   ox=cut+407-shift
   oy=a[i,2];D.ellipse((ox-14,oy-14,ox+14,oy+14),outline=white,width=2);text(D,ox+19,oy,'#37',17,white,3)
  main=both
 im.paste(main,(X,Y));d=ImageDraw.Draw(im)
 for l,r,s in subs:
  if l<=t<r:
   bw=font(30).getlength(s)+58;box(d,640-bw/2,634,bw,56,'#03080f',14,edge);text(d,640,661,s,30,white,0,'mm')
 return im
if __name__=='__main__':
 def st(t):return ('00:00:%06.3f'%t).replace('.',',')
 (R/'S04.srt').write_text('\n\n'.join(f'{j}\n{st(l)} --> {st(r)}\n{s}' for j,(l,r,s) in enumerate(subs,1)),encoding='utf-8-sig')
 cmd=[FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','30','-i','-','-ss','32.313','-t','9.423','-i',voice,'-map','0:v','-map','1:a','-af','volume=13dB','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(R/'EP03_S04.mp4')]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE);held=[];changed=[]
 for k in range(N):
  t=k/30;a=state(t,False);b=state(t,True);diff=a[np.any(a!=b,axis=1),0].tolist();assert diff==([] if t<=3.35 else [37]);changed.append(diff)
  if t>=4.1:held.append(b[i].tolist())
  im=frame(t,a,b);proc.stdin.write(im.tobytes())
  if k in [76,137,202]:im.save(R/f'frame{k}.png')
 proc.stdin.close();assert proc.wait()==0;assert np.ptp(np.array(held),axis=0).max()<1e-8
 print('verified frames',N,'edited frames',sum(bool(x) for x in changed),'held',held[-1])
