"""Motores de rosto (instalados à parte). Pasta: variável ENTREVISTA_MOTORES ou motores.txt ao lado deste ficheiro.
python rosto.py labial video.mp4 voz.m4a saida.mp4
python rosto.py animar retrato.jpg conducao.mp4 pasta_saida"""
import os,sys,subprocess as sp,pathlib,tempfile
P=pathlib.Path
def motores():
 f=P(__file__).with_name('motores.txt')
 v=os.environ.get('ENTREVISTA_MOTORES') or (f.read_text(encoding='utf-8-sig').strip() if f.exists() else '')
 assert v and (P(v)/'LivePortrait/.venv/Scripts/python.exe').exists(),'Motores não encontrados: defina ENTREVISTA_MOTORES'
 return P(v).resolve()
def chamar(*a):
 m=motores()
 env=dict(os.environ,PYTHONUTF8='1',HF_HUB_OFFLINE='1')
 sp.run([str(m/'LivePortrait/.venv/Scripts/python.exe'),'-u',str(P(__file__).resolve()),'_'+a[0],*a[1:]],check=True,env=env)
def labial(video,audio,out):
 m=motores();sys.path[:0]=[str(m/'lipdeps'),str(m/'MuseTalk')]
 import torch,cv2,numpy as np
 from musetalk.models.vae import VAE
 from musetalk.models.unet import UNet
 from transformers import WhisperModel,WhisperFeatureExtractor
 torch.set_num_threads(5);torch.set_grad_enabled(False);torch.manual_seed(42)
 root=str(m/'MuseTalk/models')+'/'
 assert not P(out).exists(),'saida já existe'
 cap=cv2.VideoCapture(video);fps=cap.get(cv2.CAP_PROP_FPS);frames=[]
 while True:
  ok,im=cap.read()
  if not ok:break
  frames.append(im)
 pcm=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',audio,'-ar','16000','-ac','1','-f','f32le','-']),dtype=np.float32)
 n=min(len(frames),int(len(pcm)/16000*fps))
 assert n>0,'sem quadros ou sem áudio'
 det=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
 boxes=[]
 for im in frames[:n]:
  f=det.detectMultiScale(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),1.1,5,minSize=(80,80))
  boxes.append(max(f,key=lambda r:r[2]) if len(f) else None)
 achados=sum(b is not None for b in boxes)
 assert achados>=n*.6,f'rosto frontal em só {achados}/{n} quadros'
 ex=WhisperFeatureExtractor.from_pretrained(root+'whisper');w=WhisperModel.from_pretrained(root+'whisper')
 hs=[]
 for i in range(0,len(pcm),480000):
  seg=pcm[i:i+480000]
  h=w.encoder(ex(seg,sampling_rate=16000,return_tensors='pt').input_features,output_hidden_states=True).hidden_states
  hs.append(torch.stack(h,dim=2)[:,:max(1,int(len(seg)/320))])
 y=torch.cat(hs,dim=1);del w
 y=torch.cat([torch.zeros_like(y[:,:4]),y,torch.zeros_like(y[:,:20])],dim=1)
 v=VAE(root+'sd-vae');u=UNet(root+'musetalkV15/musetalk.json',root+'musetalkV15/unet.pth',device='cpu');u.model.eval()
 mask=np.zeros((256,256),np.float32)
 cv2.ellipse(mask,(128,188),(82,54),0,0,360,1,-1)
 mask=cv2.GaussianBlur(mask,(31,31),0)[...,None]
 with tempfile.TemporaryDirectory() as tmp:
  for i in range(n):
   im=frames[i]
   if boxes[i] is not None:
    perto=[b for b in boxes[max(i-2,0):i+3] if b is not None]
    x,t,b,h=map(int,np.median(perto,axis=0))
    y0,y1,x0,x1=max(t-h//20,0),min(t+h+h//7,im.shape[0]),x,min(x+b,im.shape[1])
    crop=cv2.resize(im[y0:y1,x0:x1],(256,256))
    k=int(i*50/fps)+6  # compensa o atraso medido da boca (~0,12 s)
    feat=u.pe(y[:,k:k+10].reshape(1,50,384))
    lat=u.model(v.get_latents_for_unet(crop),torch.tensor([0]),encoder_hidden_states=feat).sample
    face=v.decode_latents(lat)[0]
    novo=(face*mask+crop*(1-mask)).astype(np.uint8)
    im=im.copy();im[y0:y1,x0:x1]=cv2.resize(novo,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4)
   assert cv2.imwrite(str(P(tmp)/f'{i:06}.png'),im)
   if i%25==0:print('quadro',i,'/',n,flush=True)
  sp.run(['ffmpeg','-v','error','-n','-framerate',str(fps),'-i',str(P(tmp)/'%06d.png'),'-i',audio,'-map','0:v','-map','1:a:0','-frames:v',str(n),'-pix_fmt','yuv420p','-c:v','libx264','-crf','16','-c:a','aac','-t',str(n/fps),out],check=True)
 sp.run(['ffmpeg','-v','error','-xerror','-i',out,'-f','null','-'],check=True)
 print('OK',out,n,'quadros, rosto em',achados,flush=True)
def animar(foto,conducao,pasta):
 m=motores()/'LivePortrait'
 sp.run([sys.executable,'inference.py','--flag-force-cpu','--no-flag-use-half-precision','-s',str(P(foto).resolve()),'-d',str(P(conducao).resolve()),'-o',str(P(pasta).resolve())],cwd=m,check=True)
if __name__=='__main__':
 cmd,*a=sys.argv[1:]
 if cmd=='labial':chamar('labial',*[str(P(x).resolve()) for x in a])
 elif cmd=='animar':chamar('animar',*[str(P(x).resolve()) for x in a])
 elif cmd=='_labial':labial(*a)
 elif cmd=='_animar':animar(*a)
 else:sys.exit(__doc__)
