"""U.json 검사: 데이터를 고친 뒤 build_data.py 전에 실행해요.
실행: python tools/check_data.py   (문제가 없으면 'OK'만 나와요)"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
U = json.load(open(ROOT / "tools" / "U.json", encoding="utf-8"))
errs = []
def bad(u, msg): errs.append(f"{u+1}단계 {U[u].get('t','?')}: {msg}")
def why(n, at, d):  # 풀이 {w: [[영어, 뜻]...], n: "설명"}
    if not isinstance(d, dict) or not (d.get("w") or d.get("n")): bad(n, f"{at} 풀이는 {{w, n}} 모양이어야 함"); return
    if any(len(p) != 2 for p in d.get("w", [])): bad(n, f"{at} 낱말 풀이는 [영어, 뜻] 쌍이어야 함")

for n, u in enumerate(U):
    for k in ("g", "t", "k", "ana", "tb", "fig", "x", "m", "q"):
        if k not in u: bad(n, f"'{k}' 없음")
    for i, q in enumerate(u.get("q", [])):
        if len(q) not in (3, 4) or not isinstance(q[1], list): bad(n, f"q[{i}] 모양이 [문제, [보기...], 해설, (풀이)]이 아님"); continue
        if len(q) == 4: why(n, f"q[{i}]", q[3])
        if len(q[1]) < 2: bad(n, f"q[{i}] 보기가 2개 미만")
        if len(set(q[1])) != len(q[1]): bad(n, f"q[{i}] 같은 보기가 두 번 나옴")
        if not q[2].strip(): bad(n, f"q[{i}] 해설이 비어 있음")
        # 빈칸 영어 문장은 끝에 (한국어 뜻)이 꼭 있어야 해요. 문제 자체가 한국어면 괜찮아요.
        if "___" in q[0] and not re.search(r"\([^()]*[가-힣][^()]*\)\s*$", q[0]) and not re.search(r"[가-힣]", q[0]):
            bad(n, f"q[{i}] 끝에 (한국어 뜻)이 없음: {q[0]}")
    for i, x in enumerate(u.get("x", [])):
        if len(x) not in (2, 3) or not x[0].strip(): bad(n, f"x[{i}] 모양이 [영어, 한국어, (풀이)]가 아님"); continue
        if len(x) == 3: why(n, f"x[{i}]", x[2])
    if len(u.get("x", [])) < 3: bad(n, "x 예문이 3개 미만 (문장 만들기에 필요)")
    if len(u.get("m", [])) != 4: bad(n, "m 짝 맞추기는 꼭 4쌍")
    st = u.get("st")
    if st:
        used = []
        for j, s in enumerate(st):
            for k in ("t", "h", "r", "f", "q", "x"):
                if k not in s: bad(n, f"스텝 {j+1} '{k}' 없음")
            for i in s.get("q", []):
                if not 0 <= i < len(u["q"]): bad(n, f"스텝 {j+1} q 번호 {i}가 없음")
            for i in s.get("x", []):
                if not 0 <= i < len(u["x"]): bad(n, f"스텝 {j+1} x 번호 {i}가 없음")
            if len(s.get("q", [])) < 4: bad(n, f"스텝 {j+1} 문제가 4개 미만")
            if not s.get("x"): bad(n, f"스텝 {j+1} 예문(x)이 없음")
            used += s.get("q", [])
        if sorted(used) != list(range(len(u["q"]))):
            bad(n, "스텝들이 q를 빠짐없이, 겹치지 않게 나눠 갖지 않음")

if errs:
    print("\n".join(errs)); sys.exit(1)
print("OK", len(U), "단원,", sum(len(u["q"]) for u in U), "문제,", sum(1 for u in U if u.get("st")), "단원에 스텝")
