from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import math,random,subprocess
R=Path(__file__).resolve().parent
ff='D:/geshi/FormatFactory/ffmpeg.exe';voice='D:/剪映/12月25日/12月25日.mp3'
photo=Image.open(R.parents[1]/'ep03_static/raw/ai_cinematic.png').convert('RGB')
navy='#080d19';panel='#101b2e';edge='#273953';white='#eff6ff';gray='#98adc5';mint='#7de1bd';blue='#68b6ff';gold='#ffb456';purple='#c5a3ff'
from functools import lru_cache
@lru_cache(None)
def font(n,k):return ImageFont.truetype('C:/Windows/Fonts/'+['msyhbd.ttc','consola.ttf','msyh.ttc','consolab.ttf'][k],n)
def txt(x,y,s,n=20,c=white,k=0,a='lm'):d.text((round(x),round(y)),s,font=font(n,k),fill=c,anchor=a)
def box(x,y,w,h,c,r=8,o=None):d.rounded_rectangle((round(x),round(y),round(x+w),round(y+h)),r,fill=c,outline=o)
def e(t,a,b):return .5-.5*math.cos(math.pi*max(0,min(1,(t-a)/(b-a))))
subs=[(0,2.59,'AI 生成视频强在写实和想象，'),(2.82,4.94,'代码强在精确和可控。'),(5.08,7.53,'讲知识、做数据、做流程，'),(7.54,8.55,'用代码；'),(8.72,10.15,'拍风景、演人物，'),(10.28,11.78,'用 AI 生成。')]
r=random.Random(52);specks=[(r.random(),r.random(),r.random()) for i in range(55)]
def frame(t):
 global d
 im=Image.new('RGB',(1280,720),navy);d=ImageDraw.Draw(im);box(0,0,1280,40,'#111c2d',0)
 for i,c in enumerate(('#ff7364','#ffc256','#52dc99')):box(20+i*18,15,10,10,c,5)
 txt(112,20,'rain.py',17,gray,1);txt(236,20,'compare.py',17,white,1);box(224,38,129,2,blue,0);txt(1242,21,'Python  /  30 fps',16,gray,1,'rm')
 cut=round(640+172*e(t,0,1.12)-352*e(t,2.23,3.09)+352*e(t,8.11,8.93)-172*e(t,11.18,12.34));L=cut-36;X=cut+14;W=1256-X
 for x,w in [(24,L),(X,W)]:box(x,61,w,545,panel,12,edge)
 txt(46,91,'AI 生成',22,gold if cut>=640 else white);txt(cut-34,91,'写实 · 想象',19,white,0,'rm');txt(X+22,91,'代码生成',22,mint if cut<=640 else white);txt(1234,91,'精确 · 可控',19,white,0,'rm')
 # Landscape stays centered as the viewport changes. The slow pan is independent of the divider.
 w=L-20;h=474;scale=1.03+.07*e(t,0,4)+.12*e(t,8,11.6);sw=photo.height*w/h/scale;sh=photo.height/scale;cx=photo.width*(.49+.035*math.sin(t*.65));cy=photo.height*(.5+.019*math.sin(t*.37))
 region=(cx-sw/2,cy-sh/2,cx+sw/2,cy+sh/2);bg=photo.resize((w,h),Image.Resampling.BICUBIC,box=region);p=ImageDraw.Draw(bg,'RGBA')
 for ax,ay,z in specks:
  px=(ax*w+t*18*z)%w;py=(ay*h-t*9*z)%h;p.ellipse((px,py,px+1.7*z,py+1.7*z),fill=(255,224,173,int(160*z)))
 for j in range(130):p.line((0,473-j,w,473-j),fill=(4,10,22,round(207*(1-j/130)**1.5)))
 im.paste(bg,(34,120));txt(55,557,'风景',26,white);txt(125,557,'/',22,gold,1);txt(151,557,'人物',26,white);txt(221,557,'/',22,gold,1);txt(248,557,'氛围',26,white)
 # A fixed-scale bar chart demonstrates that only one value changes.
 left=X+19;rw=W-38;box(left,120,rw,102,'#080f1e',9,edge);val=37 if t<3.63 else 82
 txt(left+14,149,'01',16,gray,1);txt(left+14,191,'02',16,gray,1);txt(left+52,149,'data = [',20,blue,1);txt(left+147,149,'48,',20,white,1)
 if 2.8<t<4.95:box(left+185,132,35,34,'#4c391e',5)
 txt(left+191,149,str(val),20,gold,3);txt(left+216,149,', 65, 52]',20,white,1);txt(left+52,191,'draw_bars(data)',20,mint,1)
 growth=e(t,3.63,4.2);bars=[48,37+45*growth,65,52];base=440
 for i in range(4):
  y=base-i*51;box(left,y,rw,1,edge,0)
 for i,v in enumerate(bars):
  x=left+rw*(i+.5)/4;bw=min(78,rw/7);height=(v*1.88)*e(t,.1+i*.09,.94+i*.09);col=gold if i==1 else '#528dc9';box(x-bw/2,base-height,bw,height,col,5)
  if t>.99:txt(x,base-height-21,str(round(v)),24,col if i==1 else white,3,'mm')
 if 3.04<t<4.94:
  x=left+rw*1.5/4;d.line((left+202,170,left+202,173,left+351,173,left+351,227,x,245,x,base-bars[1]*1.88-42),fill=gold,width=2)
 box(left,471,rw,1,edge,0)
 for i,(s,start) in enumerate([('讲知识',5.04),('做数据',5.87),('做流程',6.91)]):
  x=left+i*(rw+26)/3;b=(rw-52)/3;u=e(t,start,start+.38);y=510+10*(1-u);box(x,y,b,52,'#143e42' if u>.5 else '#16243a',8,mint if u>.5 else edge);txt(x+b/2,y+26,s,20,mint if u>.5 else gray,0,'mm')
  if i<2:txt(x+b+13,541,'›',27,mint if u>.5 else gray,0,'mm')
 box(cut-1,69,2,530,blue,0);box(cut-10,300,20,56,blue,9);txt(cut,328,'↔',16,navy,0,'mm')
 for a,b,s in subs:
  if a<=t<b:
   width=font(30,0).getlength(s)+58;box(640-width/2,634,width,56,'#03080f',14,edge);txt(640,661,s,30,white,0,'mm')
 return im
if __name__=='__main__':
 def st(t):return ('00:00:%06.3f'%t).replace('.',',')
 (R/'S05.srt').write_text('\n\n'.join(f'{i}\n{st(a)} --> {st(b)}\n{s}' for i,(a,b,s) in enumerate(subs,1)),encoding='utf-8-sig')
 p=subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','30','-i','-','-ss','41.736','-t','12.507','-i',voice,'-map','0:v','-map','1:a','-af','volume=13dB','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(R/'EP03_S05.mp4')],stdin=subprocess.PIPE)
 for i in range(376):
  im=frame(i/30);p.stdin.write(im.tobytes())
  if i in (48,99,132,228,310):im.save(R/f'frame{i}.png')
 p.stdin.close();assert p.wait()==0
