# Transcribes V/mix.wav so names and numbers can be checked
import sherpa_onnx as o,soundfile as sf,sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/dl/sherpa-onnx-whisper-base.en/base.en-'
R=o.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt')
a,sr=sf.read(sys.argv[1]+'/mix.wav',dtype='float32')
for s in range(0,int(len(a)/sr)+1,15):
    q=R.create_stream();q.accept_waveform(sr,a[s*sr:(s+15)*sr,0]);R.decode_stream(q);print(q.result.text)
