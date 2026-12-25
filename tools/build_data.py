import json, hashlib, os, sys, regex, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, os.path.dirname(__file__))
from content import COMIC, W, I, T

OUT = str(ROOT)  # data.js가 여기에 생겨요
U = json.load(open(ROOT / "tools" / "U.json", encoding="utf-8"))
for u, c in zip(U, COMIC):
    u["c"] = c
book = lambda B: [{"id": i, "t": t, "l": [list(x) for x in l]} for i, t, l in B]
D = {"U": U, "W": book(W), "I": book(I), "T": [{"t": t, "l": l} for t, l in T]}
# 단어장 보강 (tools/fetch_extra.py가 만든 것): 발음 기호 + Tatoeba 예문
_ex = ROOT / "tools" / "extra.json"
if _ex.exists():
    D["EX"] = {k: {kk: (v[kk] if kk == "ipa" else [t[:2] for t in v[kk]]) for kk in ("ipa", "tx") if v.get(kk)}
               for k, v in json.load(open(_ex, encoding="utf-8")).items()}
    D["EX"] = {k: v for k, v in D["EX"].items() if v}

# pictures
TW = os.environ.get("TWEMOJI_DIR", str(ROOT / "tools" / "twemoji"))  # npm pack @twemoji/svg@15.0.0 후 package 폴더
def svg_for(e):
    cps = [f"{ord(c):x}" for c in e]
    for cand in ("-".join(cps), "-".join(c for c in cps if c != "fe0f")):
        p = f"{TW}/{cand}.svg"
        if os.path.exists(p):
            return open(p).read().replace('xmlns="http://www.w3.org/2000/svg" ', 'xmlns="http://www.w3.org/2000/svg" aria-hidden="true" ')
    return None
emo = set()
for c in COMIC:
    for p in c:
        emo.update(regex.findall(r"\X", p[0]))
for B in (W, I):
    for _, _, l in B:
        for x in l:
            if x[2]: emo.add(x[2])
for u in U:  # 스텝 설명의 그림 카드 ["p", 라벨, [[그림, 영어, 뜻, 꼬리표]]]
    for s in u.get("st", []):
        for f in s["f"]:
            if f[0] == "p":
                emo.update(c[0] for c in f[2])
pics, missing = {}, []
for e in sorted(emo):
    s = svg_for(e)
    if s: pics[e] = s
    else: missing.append(e)
print("pics", len(pics), "missing", missing)

# audio
texts = set()
for u in U:
    texts.update(x[0] for x in u["x"])
    texts.update(p[1] for p in u["c"])
for B in (W, I):
    for _, _, l in B:
        for x in l:
            texts.add(x[0]); texts.add(x[3])
            for k in (5, 6):
                for s in (x[k] if len(x) > k else ()): texts.add(s[1] if k == 5 else s[0])
            # 동사 변화 버튼이 읽는 말 (index.html vcard와 똑같이 만들어요)
            if len(x) > 7 and x[7]: texts.add(", ".join([x[0], x[7][0], x[7][1]]).replace("/", " or "))
for _, l in T:
    for x in l: texts.add(x[0]); texts.add(x[3])
aud = {t: "a/" + hashlib.md5(t.encode()).hexdigest()[:10] + ".mp3" for t in sorted(texts)}
# 소리 파일이 없는 문장은 연결하지 않아요 → 앱이 바로 휴대폰 음성으로 읽어 줘요 (--audio로 만들 때는 모두 연결)
if "--audio" not in sys.argv:
    aud = {t: f for t, f in aud.items() if os.path.exists(f"{OUT}/audio_src/{f[2:]}")}
print("texts", len(texts))
D["AUD"] = aud
js = "window.DATA=" + json.dumps(D, ensure_ascii=False).replace("<", "\\u003c") + ";\nwindow.PICS=" + json.dumps(pics, ensure_ascii=False) + ";\n"
open(f"{OUT}/data.js", "w", encoding="utf-8", newline="\n").write(js)
print("data.js", len(js))

if "--audio" in sys.argv:
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(os.environ.get("KOKORO_MODEL", str(ROOT / "tools" / "kokoro-v1.0.int8.onnx")), os.environ.get("KOKORO_VOICES", str(ROOT / "tools" / "voices-v1.0.bin")))
    os.makedirs(f"{OUT}/audio_src", exist_ok=True)
    n = 0
    for t, f in aud.items():
        dst = f"{OUT}/audio_src/{os.path.basename(f)}"
        if os.path.exists(dst): continue
        single = len(t.split()) <= 4 and not t.endswith((".", "!", "?"))
        s, sr = k.create(t + ("." if single else ""), voice="af_heart", speed=0.9 if single else 0.95, lang="en-us")
        sf.write(str(ROOT / "tools" / "_tmp.wav"), s, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / "tools" / "_tmp.wav"), "-af", "silenceremove=start_periods=1:start_threshold=-50dB,apad=pad_dur=0.15", "-ac", "1", "-b:a", "48k", dst], check=True)
        n += 1
        if n % 25 == 0: print(n, flush=True)
    # sound effects
    def tone(name, spec):
        if os.path.exists(f"{OUT}/audio_src/{name}.mp3"): return
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", spec, "-ac", "1", "-b:a", "64k", f"{OUT}/audio_src/{name}.mp3"], check=True)
    tone("ok", "aevalsrc='0.35*sin(2*PI*(if(lt(t,0.11),523,784))*t)*exp(-6*mod(t,0.11))':d=0.26")
    tone("no", "aevalsrc='0.3*sin(2*PI*(if(lt(t,0.13),220,175))*t)*exp(-4*mod(t,0.13))':d=0.3")
    tone("win", "aevalsrc='0.3*sin(2*PI*(if(lt(t,0.1),523,if(lt(t,0.2),659,if(lt(t,0.3),784,1047))))*t)*exp(-3*mod(t,0.1))':d=0.55")
    print("audio done", n)
