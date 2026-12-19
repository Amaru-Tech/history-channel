import numpy as np, soundfile as sf, sys, subprocess
SR=48000; DUR=float(sys.argv[4]) if len(sys.argv)>4 else 17.0; N=int(DUR*SR)
vo_path, out_path = sys.argv[1], sys.argv[2]
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",vo_path,"-ar",str(SR),"-ac","1","/home/claude/out/_vo48.wav"],check=True)
v,_=sf.read("/home/claude/out/_vo48.wav"); v=np.pad(v,(0,max(0,N-len(v))))[:N]
m,_=sf.read(sys.argv[3] if len(sys.argv)>3 else "/home/claude/out/music_minimal.wav"); m=m[:N]
# ducking envelope from voice
w=int(0.05*SR); e=np.sqrt(np.convolve(v**2,np.ones(w)/w,"same"))
act=(e>0.02).astype(float)
k=int(0.25*SR); act=np.convolve(act,np.ones(k)/k,"same"); act=np.clip(act*2,0,1)
gain=0.30-0.17*act
t=np.arange(N)/SR; gain*=np.clip((DUR-t)/0.7,0,1)
mix=m*gain[:,None]+v[:,None]
mix/=max(1,np.abs(mix).max()/0.95)
sf.write(out_path,mix,SR)
