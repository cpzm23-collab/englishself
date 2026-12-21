"""단어장·숙어장 보강: Tatoeba 예문(+한국어 번역)과 Free Dictionary 발음(기호+소리)을 받아 tools/extra.json에 저장.

  python tools/fetch_extra.py          # 받은 적 없는 것만 받기 (tools/.cache에 원본 저장)
  python tools/build_data.py           # extra.json을 data.js에 넣기

- 예문: Tatoeba (CC BY 2.0 FR) — 9단어 이하, 한국어 번역이 있는 것, 아이에게 맞지 않는 단어가 든 것은 제외.
- 발음: Free Dictionary API → 위키미디어 공용 소리 (CC BY-SA). 소리 파일이 없는 단어만 audio_src에 받음.
키가 필요 없는 공개 API라 .env를 쓰지 않아요.
"""
import hashlib, json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from content import W, I

CACHE = ROOT / "tools" / ".cache"; CACHE.mkdir(exist_ok=True)
OUT = ROOT / "tools" / "extra.json"
AUD = ROOT / "audio_src"
UA = {"User-Agent": "Mozilla/5.0 (compatible; vocab-builder/1.0)"}
BLOCK = set("""kill killed killing die died dead death murder suicide gun guns shoot shot bomb war weapon blood bloody
drunk beer wine whiskey vodka alcohol drink drinks drinking cigarette cigarettes smoke smoking drug drugs sex sexy naked
hate stupid idiot damn hell fuck shit bitch ass ugly fat divorce prison jail steal stole thief poison sexist racist
girlfriend boyfriend kiss kissed date dating marry married wife husband hurt""".split())

def get(url, name):
    f = CACHE / (hashlib.md5(url.encode()).hexdigest()[:16] + "-" + re.sub(r"\W+", "_", name)[:30] + ".json")
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))
    time.sleep(0.6)  # 공개 API에 부담 주지 않게 천천히
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        data = {"_error": e.code}
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        print("  건너뜀(연결 실패):", name, e, flush=True); return {"_error": "net"}  # 저장 안 함 → 다음에 다시 시도
    f.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data

def ok_en(t):
    ws = re.findall(r"[A-Za-z']+", t.lower())
    return 2 <= len(ws) <= 9 and len(t) <= 60 and not (set(ws) & BLOCK) and t[0].isupper() and t[-1] in ".!?"

def ok_ko(t):
    return re.search(r"[가-힣]", t) and not re.search(r"[A-Za-z]{3,}", t) and len(t) <= 60

def tatoeba(term, skip):
    q = term.replace("one's", "").replace("-ing", "").strip()
    q = re.sub(r"\s+", " ", q)
    query = "=" + q if " " not in q else '"' + q + '"'
    url = "https://tatoeba.org/en/api_v0/search?" + urllib.parse.urlencode(
        {"from": "eng", "to": "kor", "query": query, "orphans": "no", "unapproved": "no", "sort": "words"})
    d = get(url, "tt-" + term)
    out = []
    for r in d.get("results", []):
        en = r["text"].strip()
        if r.get("correctness", 0) < 0 or not ok_en(en) or en in skip: continue
        trs = [t for grp in r.get("translations", []) for t in grp if t.get("lang") == "kor" and t.get("correctness", 0) >= 0]
        trs.sort(key=lambda t: not t.get("isDirect"))
        ko = next((t["text"].strip() for t in trs if ok_ko(t["text"])), None)
        if ko: out.append([en, ko, r["id"]])
        if len(out) == 2: break
    return out

def dictionary(word):
    d = get("https://api.dictionaryapi.dev/api/v2/entries/en/" + urllib.parse.quote(word), "fd-" + word)
    if not isinstance(d, list): return None
    ph = [p for e in d for p in e.get("phonetics", [])]
    rank = lambda p: (0 if p.get("audio", "").endswith("-us.mp3") else 1 if p.get("audio") else 2)
    ph.sort(key=rank)
    ipa = next((p["text"] for p in ph if p.get("text")), d[0].get("phonetic"))
    best = ph[0] if ph and ph[0].get("audio") else None
    return {"ipa": ipa, "audio": best and best["audio"], "src": best and best.get("sourceUrl"),
            "lic": best and best.get("license", {}).get("name")}

def main():
    extra = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    items = [(w, False) for _, _, l in W for w in l] + [(w, True) for _, _, l in I for w in l]
    got_aud = 0
    for n, (w, idiom) in enumerate(items, 1):
        term = w[0]; e = extra.get(term, {})
        if "tx" not in e: e["tx"] = tatoeba(term, {w[3]})
        if not idiom and "ipa" not in e:
            info = dictionary(term) or {}
            e["ipa"] = info.get("ipa")
            f = AUD / (hashlib.md5(term.encode()).hexdigest()[:10] + ".mp3")
            if info.get("audio") and not f.exists():
                try:
                    with urllib.request.urlopen(urllib.request.Request(info["audio"], headers=UA), timeout=20) as r:
                        f.write_bytes(r.read())
                    got_aud += 1
                    e["au"] = [info["src"], info["lic"]]
                except (urllib.error.URLError, TimeoutError) as err:
                    print("  소리 없음:", term, err, flush=True)
        extra[term] = e
        if n % 20 == 0:
            OUT.write_text(json.dumps(extra, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n")
            print(n, "/", len(items), flush=True)
    OUT.write_text(json.dumps(extra, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n")
    print("done; 예문 있는 단어", sum(1 for v in extra.values() if v.get("tx")), "/ 발음기호", sum(1 for v in extra.values() if v.get("ipa")), "/ 새 소리", got_aud)

if __name__ == "__main__":
    main()
