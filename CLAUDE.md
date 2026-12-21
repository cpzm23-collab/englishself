# CLAUDE.md — 중등 영문법 한 걸음

모바일 우선 영어 학습 게임 웹앱. 빌드 없음: `index.html`(CSS+JS 한 파일) + `data.js` + `aud0~3.js`.
자세한 내용은 HANDOFF.md를 먼저 읽을 것.

## 작업 규칙
- 사용자는 한국어로 대화함. 답변은 한국어로, 쉽게, 비유 1개 이상.
- 화면 수정은 `index.html`에서. 데이터(단원·단어·만화) 수정은 `tools/U.json`, `tools/content.py`를 고친 뒤 `python tools/build_data.py`로 `data.js`를 다시 만들 것. `data.js`를 손으로 고치지 말 것.
- 새 영어 문장이 생기면 `python tools/build_data.py --audio`로 `audio_src/`에 소리를 만들 것. (`python tools/pack_audio.py`는 아티팩트용 `aud0~3.js`가 필요할 때만)
- 소리는 `audio_src/*.mp3`를 누를 때 받음. `aud0~3.js`를 처음부터 불러오게 되돌리지 말 것 (4MB를 미리 받게 됨).
- 퀴즈 보기 배열은 항상 첫 번째가 정답 (화면에서 섞음).
- 단원·문제·스텝 추가는 `.claude/skills/add-lesson/SKILL.md` 순서대로. 고친 뒤 `python tools/check_data.py`가 OK여야 함.
- `U.json`의 q·x 배열은 끝에만 추가 (오답노트·복습 일정이 번호로 기억함). 단원도 끝에만 추가.
- 기준 화면 375×667: 만화 페이지 3컷이 세로로 내리지 않아도 다 보여야 함.
- 대비 4.5 이상, 누르는 크기 44px 이상, 입력 글자 16px 이상.
- 기록은 localStorage `eg-v2` 키. 저장 구조를 바꾸면 예전 기록을 변환하는 코드를 넣을 것.
- 캐릭터는 오리지널(퐁이·달수·깡이)만. 다른 작품의 캐릭터를 그리거나 닮게 그리지 않음.

## 실행
```powershell
python -m http.server 8000   # http://localhost:8000
```

## 다음 할 일
HANDOFF.md 8번 참고. 1순위는 "듣고 그림 고르기"에 그림이 분명한 명사만 나오게 하기.
