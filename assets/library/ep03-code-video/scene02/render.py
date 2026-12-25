from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import numpy as np, math,subprocess,sys
R=Path(__file__).resolve().parent
F='D:/geshi/FormatFactory/ffmpeg.exe';V='D:/剪映/12月25日/12月25日.mp3'
W,H=1280,720; S=2
ink='#080d19'; panel='#0e1728'; edge='#253550'; pale='#eff6ff'; gray='#8ea5bf'; blue='#68b6ff'; mint='#7de1bd'; gold='#ffb456'; purple='#cea7ff'
@lru_cache(None)
def font(sz,k):return ImageFont.truetype('C:/Windows/Fonts/'+['msyhbd.ttc','consola.ttf','consolab.ttf','msyh.ttc'][k],sz*S)
def txt(x,y,s,size,color=pale,k=0,anchor='lm'):
 d.text((round(x*S),round(y*S)),s,font=font(size,k),fill=color,anchor=anchor)
def rect(x,y,w,h,c,r=0,o=None):
 d.rounded_rectangle(tuple(round(q*S) for q in (x,y,x+w,y+h)),r*S,fill=c,outline=o,width=S)
def line(pts,c,w=1):d.line([(round(x*S),round(y*S)) for x,y in pts],fill=c,width=round(w*S),joint='curve')
def ease(x):
 x=max(0,min(x,1));return (1-math.cos(math.pi*x))/2
def e(t,a,b):return ease((t-a)/(b-a))
def pulse(t,a,b,c):return e(t,a,b)-e(t,b,c)
# Green-screen extraction. All deformations are tied to the same fixed scale rig.
im=Image.open(R.parents[1]/'ep03_static/raw/pose_dial.png').convert('RGB').resize((980,980),Image.Resampling.LANCZOS)
a=np.asarray(im,dtype=float);r,g,b=a.transpose(2,0,1);alpha=np.clip((65-(g-np.maximum(r,b)))/55,0,1);bw=np.clip(((r+b)/2-10)*1.09,0,255);rig=Image.fromarray(np.stack([bw,bw,bw,alpha*255],axis=2).astype('uint8'))
axis=np.arange(0,101,2);X,Y=np.meshgrid(axis,axis)
def cat(t):
 # segment weights in percentage coordinates: free paw, tail, head and shoulders; feet anchored
 lean= -19+13*e(t,.2,1.4)+7*e(t,2.1,3.55)-12*e(t,4.2,5.1)+12*e(t,6,7.6)+7*e(t,7.75,8.18)-20*e(t,8.55,9.44)+10*e(t,10.2,11.8)
 yaw= .10*math.cos(t*1.23)-.17*pulse(t,4,5.65,6.65)+.18*pulse(t,7.48,8.49,9.19)
 lift=pulse(t,1.0,1.62,2.5)*.4+pulse(t,5.83,6.51,7.53)+.37*pulse(t,9.35,10.02,10.75)
 contact=pulse(t,7.14,7.87,9.10); pull=e(t,7.9,8.37)-e(t,8.52,9.53)
 hand=np.clip((X-64)/14,0,1)*np.clip((Y-37)/8,0,1)*np.clip((68-Y)/9,0,1)
 tail=np.clip((35-X)/10,0,1)*np.clip((74-Y)/13,0,1)
 head=np.clip((65-Y)/16,0,1)*np.clip((X-25)/10,0,1)*(1-hand)
 body=np.clip((82-Y)/25,0,1)*(1-tail)*(1-hand)
 dx=lean*body-(Y-49)*4.9*yaw*head+hand*(-42+45*contact-10*lift+5*pull)+tail*12*math.sin(3*t)
 dy=head*((X-56)*4.9*yaw+8*math.sin(2.1*t)+11*pull)+hand*(-15-32*lift-30*contact+60*pull)+tail*9*math.cos(t*3)+body*4*math.sin(t*2.1)
 v=np.stack([X*9.8-2*dx,Y*9.8-2*dy],axis=-1); v=v.tolist()
 mesh=[((round(j*19.6),round(i*19.6),round((j+1)*19.6),round((i+1)*19.6)),v[i][j]+v[i+1][j]+v[i+1][j+1]+v[i][j+1]) for i in range(50) for j in range(50)]
 p=rig.transform(rig.size,Image.Transform.MESH,mesh,Image.Resampling.BILINEAR)
 canvas.paste(p,(674*S,182*S),p)
subs=[(0,2.83,'那如果让 AI 写代码来做视频呢？'),(3.30,4.49,'代码做视频，'),(4.5,6.04,'画面是算出来的：'),(6.14,7.57,'字幕一个字不错，'),(7.66,9.23,'数字说改就改，'),(9.39,11.72,'改一处不用整段重抽。')]
def frame(t):
 global canvas,d
 canvas=Image.new('RGB',(W*S,H*S),ink);d=ImageDraw.Draw(canvas)
 rect(0,0,W,40,'#111c2d');rect(95,3,155,37,panel,6);rect(96,38,153,2,blue)
 for i,c in enumerate(['#ff7364','#ffc256','#52dc99']):rect(20+i*18,15,10,10,c,5)
 txt(115,21,'render.py',16,pale,2);txt(275,21,'preview.py',16,gray,1);txt(1240,21,'Python   /   30 fps',15,gray,1,'rm')
 for x,w,name in [(30,524,'render.py'),(572,678,'实时预览')]:
  rect(x,61,w,545,panel,14,edge);txt(x+21,86,name,18,pale,0 if x>500 else 2);line([(x,110),(x+w,110)],edge)
 txt(530,87,'●   已保存',14,mint,3,'rm');txt(1225,86,'LIVE',15,mint,2,'rm')
 # Draw the real editor as mixed Latin and Chinese runs, never raster-generated text.
 k=e(t,7.9,8.37);val='37' if k>.5 else '36'
 rows=[[('text',pale),(' = ',purple),('"字幕一个字不错"',mint)],[('number',pale),(' = ',purple),(val,gold)],[],[('def ',purple),('render',blue),('():',pale)],[('    draw_text',blue),('(text)',pale)],[('    draw_number',blue),('(number)',pale)],[],[('render',blue),('()',pale)]]
 yy=151+7*36*e(t,1.94,2.76)-7*36*e(t,4.51,5.59)+36*e(t,7.38,7.87)
 rect(42,yy-17,497,35,'#193457',5);rect(42,yy-17,3,35,blue)
 for i,row in enumerate(rows):
  y=151+i*36;txt(65,y,str(i+1).zfill(2),17,gray,1);x=114
  rem=int(max(0,t-i*.22)*53)
  for token,c in row:
   part=token[:rem];rem=max(0,rem-len(token));f=0 if any(ord(z)>127 for z in token) else 1
   txt(x,y,part,22,c,f);x+=font(22,f).getlength(part)/S
  if i==1 and 7.83<t<8.68:rect(x+3,y-13,2,26,gold)
 line([(46,444),(538,444)],edge);txt(60,473,'终端',16,gray)
 txt(60,510,'› python render.py'[:max(0,int((t-2.05)*24))],20,mint,1)
 if t>2.84:
  txt(60,546,'render()   '+str(round(100*e(t,2.86,4.35)))+'%',19,pale,1);rect(60,570,455,5,edge,2);rect(60,570,455*e(t,2.86,4.35),5,blue,2)
 rect(598,119,626,93,'#142743',10,'#304f72');txt(616,139,'text',15,blue,1)
 words='字幕一个字不错';shown=int(7*e(t,3.11,5.31));txt(910,166,words[:shown],40,pale,0,'mm')
 if shown<7:rect(910+shown*20+5,146,3,40,mint)
 if t>5.28:line([(767,196),(767+285*e(t,5.28,6.08),196)],mint,2)
 rect(1082,288,141,291,'#08111f',13,edge);txt(1152,311,'number',18,gray,1,'mm');rect(1085,417,134,68,'#214374',10,blue)
 # Clip wheel content; 36 moves down one notch, 37 arrives from above.
 offset=k+.055*pulse(t,8.32,8.4,8.55)
 for v in range(33,41):
  y=451+60*(36+offset-v)
  if 343<=y<=553:
   f=max(0,1-abs(y-451)/60);txt(1154,y,str(v),int(30+18*f),pale if f>.45 else gray,2,'mm')
 if t>9.4:
  q=e(t,9.4,9.93);rect(598,282,128*q,38,'#18374a',8)
  if q>.93:txt(662,301,'只改数字',19,mint,0,'mm')
 cat(t)
 line([(28,620),(1252,620)],edge);txt(34,643,'●  ready',15,mint,1);txt(1244,643,'UTF-8',14,gray,1,'rm')
 for a,b,s in subs:
  if a<=t<b:
   w=font(30,0).getlength(s)/S+62;rect(640-w/2,633,w,57,'#03080f',14,edge);txt(640,661,s,30,pale,0,'mm')
 return canvas.resize((W,H),Image.Resampling.LANCZOS)
if __name__=='__main__':
 def stamp(s):return ('00:00:%06.3f'%s).replace('.',',')
 (R/'S02.srt').write_text('\n\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{z}' for i,(a,b,z) in enumerate(subs,1)),encoding='utf-8-sig')
 out=R/'EP03_S02.mp4';cmd=[F,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-framerate','30','-i','-','-ss','8.403','-t','12.030','-i',V,'-map','0:v','-map','1:a','-af','volume=13dB','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(361):p.stdin.write(frame(i/30).tobytes())
 p.stdin.close();assert p.wait()==0;print(out.stat().st_size)
