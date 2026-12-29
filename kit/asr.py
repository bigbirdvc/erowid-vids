import sherpa_onnx as so,soundfile as sf,sys,json
M='/home/claude/sherpa-onnx-whisper-tiny.en/tiny.en-'
r=so.OfflineRecognizer.from_whisper(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',tokens=M+'tokens.txt')
who=sys.argv[1];n=0
for s in json.load(open('scenes.json')):
    for l in s['lines']:
        if l[2]==who:
            a,sr=sf.read(f'v{n}.wav');st=r.create_stream();import numpy as np;st.accept_waveform(sr,np.concatenate([np.zeros(sr//3),a,np.zeros(sr//2)]).astype('float32'));r.decode_stream(st);print(n,l[3],'=>',st.result.text.strip());n+=1
