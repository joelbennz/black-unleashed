import sys,subprocess as sp,json,re,pathlib
f=pathlib.Path(sys.argv[1])
p=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,duration,width,height,r_frame_rate,sample_rate','-of','json',str(f)]))
def scan(*filters):
 return sp.run(['ffmpeg','-nostdin','-hide_banner','-i',str(f),*filters,'-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
v=scan('-vf',r'scale=240:-2,blackdetect=d=0.4,select=gt(scene\,0.24),showinfo','-af','silencedetect=n=-43dB:d=0.8')
p['cortes_candidatos_s']=[float(x) for x in re.findall(r'pts_time:\s*([0-9.]+)',v)]
p['preto_s']=re.findall(r'black_start:([\d.]+) black_end:([\d.]+)',v)
p['silencio_s']=re.findall(r'silence_start: ([\d.]+)',v)
print(json.dumps(p,indent=2))
