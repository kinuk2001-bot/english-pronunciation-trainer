# 발음 훈련 (English pronunciation trainer)

iPhone 홈 화면에 추가해 쓰는 영어 발음 연습 웹앱(PWA). 서버 없음 — 정적 파일만.

- 앱: `index.html` (녹음·받아쓰기·리듬/억양 측정·규칙 기반 피드백, 기록은 기기 localStorage)
- 원고: `scripts/YYYY-MM-DD.json` + 목록 `scripts/index.json` — 매일 21:30(KST) 클라우드 예약작업이 추가
- 검증: `python3 tools/validate.py [DATE]`

## 기기 전용 현장 원고 (레포에 올리지 않음)

앱 「현장 업무 → 현장 원고 파일 불러오기」로 휴대폰의 파일을 읽어 그 기기(localStorage)에만 저장한다. 같은 날짜의 레포 현장 원고보다 우선한다.

- json: `{"date":"YYYY-MM-DD","scene":"…","situation":"…","plain":"…","marked":"…","vocab":[{"w":"…","stress":"…","note":"…"}],"summary":"…"}` (배열로 여러 날도 가능). `marked`가 `plain`과 단어가 다르면 평문으로 표시.
- txt 또는 붙여넣기: 영어 문단. `End of day · YYYY-MM-DD` 줄이 있으면 그 날짜, `📚 단어 — 뜻 | 단어 — 뜻` 줄은 어휘로 읽는다.

## 원고 형식

```json
{
  "date": "YYYY-MM-DD",
  "topic": "한국어 주제",
  "source": {"title": "매체, 날짜", "url": "https://..."},
  "readings": [{
    "kind": "news",
    "plain": "평문 — 한 문장 한 줄(\\n), 숫자는 영어 단어로",
    "marked": "표시본 — 강세 음절 대문자, 덩어리 끝 ' / ', 핵강세 **굵게**. 평문과 같은 단어·같은 순서",
    "vocab": [{"w": "milestone", "stress": "MILEstone", "note": "강세 설명"}],
    "summary": "한국어 한 줄 요약"
  }, {
    "kind": "site",
    "scene": "주간 공정회의",
    "situation": "한국어 상황 설명 한 줄 (누가·누구에게·왜)",
    "plain": "현장 업무 영어 80~120단어 — 1인칭 발화, 숫자는 영어 단어로",
    "marked": "표시 규칙은 뉴스와 같음",
    "vocab": [{"w": "...", "stress": "...", "note": "..."}],
    "summary": "한국어 번역 요지 한 줄"
  }],
  "soundPair": {
    "label": "z / dʒ",
    "tip": "혀·입 위치 팁",
    "pairs": [["zest", "jest"]],
    "inScript": {"z": ["..."], "dʒ": ["..."]}
  }
}
```
