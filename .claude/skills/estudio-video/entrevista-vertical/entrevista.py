"""Editor vertical: python entrevista.py plano.json saida.mp4"""
import sys,json,subprocess as sp,tempfile,pathlib,shutil
P=pathlib.Path
def probe(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
def run(*a):sp.run(['ffmpeg','-nostdin','-v','error','-n',*map(str,a)],check=True)
def stamp(t):
 x=round(t*100)
 return f'{x//360000}:{x//6000%60:02}:{x//100%60:02}.{x%100:02}'
def edit(plan,out):
 base=plan.resolve().parent
 cfg=json.loads(plan.read_text(encoding='utf-8-sig'))
 audio=base/cfg['audio']
 track=next(v for v in probe(audio) if v['codec_type']=='audio')
 dur=float(track['duration'])
 cuts=cfg['cortes']
 assert cuts[0][0]==0 and not out.exists()
 with tempfile.TemporaryDirectory() as temp:
  p=P(temp)
  for i,(t,file,start,*extra) in enumerate(cuts):
   end=cuts[i+1][0] if i+1<len(cuts) else dur
   count=round(end*30)-round(t*30)
   assert count>0 and start>=0 and start+count/30<=float(probe(base/file)[0]['duration'])+.04,(file,start,end)
   run('-ss',start,'-i',base/file,'-an','-vf','fps=30,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,format=yuv420p','-frames:v',count,'-preset','veryfast','-c:v','libx264','-crf',16,p/f'{i}.mp4')
   if extra==['labial']:
    sys.path.insert(0,str(P(__file__).resolve().parent));import rosto
    run('-ss',t,'-t',count/30,'-i',audio,'-vn','-c:a','pcm_s16le',p/f'{i}.wav')
    (p/f'{i}.mp4').rename(p/f'{i}b.mp4')
    rosto.chamar('labial',str(p/f'{i}b.mp4'),str(p/f'{i}.wav'),str(p/f'{i}s.mp4'))
    run('-i',p/f'{i}s.mp4','-an','-vf','fps=30,format=yuv420p','-frames:v',count,'-preset','veryfast','-c:v','libx264','-crf',16,p/f'{i}.mp4')
  (p/'cuts.txt').write_text(''.join(f"file {i}.mp4\n" for i in range(len(cuts))))
  ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Main,Arial,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,-1,0,0,0,100,100,0,0,1,3,1,5,45,45,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
  for a,b,line in cfg['legendas']:
   assert 0<=a<b<=dur+.05 and len(line)<=60
   y=round(1280*(.61 if a<cfg['close'] else .75))
   line=line.upper().replace('[',r'{\c&H4242FF&}').replace(']',r'{\c&HFFFFFF&}')
   ass+=f'Dialogue: 0,{stamp(a)},{stamp(b)},Main,,0,0,0,,'+r'{\pos(360,'+str(y)+')}'+line+'\n'
  (p/'titulos.ass').write_text(ass,encoding='utf8')
  ac=['-c:a','copy'] if track['codec_name']=='aac' else ['-c:a','aac','-b:a','192k']
  sp.run(['ffmpeg','-v','error','-n','-f','concat','-i','cuts.txt','-i',str(audio),'-map','0:v','-map','1:a:0','-vf','ass=titulos.ass','-c:v','libx264','-preset','veryfast','-crf','17',*ac,'-movflags','faststart',str(out.resolve())],cwd=p,check=True)
  streams=probe(out)
  assert len(streams)==2 and abs(float(streams[0]['duration'])-dur)<.08
  sp.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
  print('OK',out,dur)
if __name__=='__main__':edit(P(sys.argv[1]),P(sys.argv[2]))
