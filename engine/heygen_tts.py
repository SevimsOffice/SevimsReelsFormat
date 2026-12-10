# HeyGen TTS with word timestamps. Usage: python3 heygen_tts.py <name> "<text>" <words_out.json> [model]
# Writes <name>.wav (48 kHz mono) and the words file. Key is proxy-injected (X-Api-Key: dummy).
import json, subprocess, sys
name, text, out_words = sys.argv[1], sys.argv[2], sys.argv[3]
req = {"model": sys.argv[4] if len(sys.argv)>4 else "heygen-voice-1", "voice_id": "b75676306b774a8cac435795353f620c", "language": "tr", "with_timestamps": True, "text": text}
json.dump(req, open(f"{name}_req.json", "w"))
r = subprocess.run(["curl","-s","--max-time","180","-X","POST","https://api.heygen.com/v3/models/audio/tts","-H","X-Api-Key: dummy","-H","Content-Type: application/json","--data-binary",f"@{name}_req.json"],capture_output=True,text=True)
d = json.loads(r.stdout); json.dump(d, open(f"{name}_resp.json","w"))
dd = d["data"]
subprocess.run(["curl","-s","-o",f"{name}_raw.wav",dd["audio_url"]],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{name}_raw.wav","-ar","48000","-ac","1",f"{name}.wav"],check=True)
ws = [{"i":i,"w":w["text"],"start":round(w["start_time"],3),"end":round(w["end_time"],3)} for i,w in enumerate(dd["original_words"])]
json.dump({"words":ws}, open(out_words,"w"), ensure_ascii=False, indent=1)
print(name, round(dd["duration"],2), len(ws))
print(" ".join(f"{x['i']}:{x['w']}@{x['start']}" for x in ws))
