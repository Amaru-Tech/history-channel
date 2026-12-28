import sys, json, soundfile as sf, numpy as np, sherpa_onnx
EP=sys.argv[1]; sys.path.insert(0,EP); from script import L
d="/home/claude/whisper/sherpa-onnx-whisper-tiny.en/"
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"tiny.en-encoder.onnx",decoder=d+"tiny.en-decoder.onnx",tokens=d+"tiny.en-tokens.txt")
only=sys.argv[2:] 
for cid,line in L:
    if only and cid not in only: continue
    a,sr=sf.read(f"{EP}/{cid}.wav"); st=r.create_stream(); st.accept_waveform(sr,a.astype(np.float32)); r.decode_stream(st)
    print(cid,"|",line,"\n   ->",st.result.text.strip())
