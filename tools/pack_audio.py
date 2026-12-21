"""audio_src/*.mp3 를 aud0~3.js 로 묶어요 (페이지는 window.AUDB[문장] 으로 재생).
실행: python tools/pack_audio.py   (build_data.py 다음에)"""
import json, base64, os
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = (ROOT / "data.js").read_text(encoding="utf-8")
D = json.loads(s[s.index("=") + 1:s.index(";\nwindow.PICS")].replace("\\u003c", "<"))
items = [(t, ROOT / "audio_src" / os.path.basename(f)) for t, f in D["AUD"].items()]
items += [(k, ROOT / "audio_src" / f"{k}.mp3") for k in ("ok", "no", "win")]
N = 4
for c in range(N):
    part = {t: "data:audio/mpeg;base64," + base64.b64encode(p.read_bytes()).decode() for t, p in items[c::N]}
    (ROOT / f"aud{c}.js").write_text("(window.AUDB=window.AUDB||{});Object.assign(window.AUDB," + json.dumps(part, ensure_ascii=False) + ");", encoding="utf-8")
print("packed", len(items))
