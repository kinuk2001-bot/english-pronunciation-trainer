# 발음 훈련 (English pronunciation trainer)

iPhone 홈 화면에 추가해 쓰는 영어 발음 연습 웹앱(PWA). 서버 없음 — 정적 파일만.

- 앱: `index.html` (녹음·받아쓰기·리듬/억양 측정·규칙 기반 피드백, 기록은 기기 localStorage)
- 원고: `scripts/YYYY-MM-DD.json` + 목록 `scripts/index.json` — 매일 21:30(KST) 클라우드 예약작업이 추가
- 검증: `python3 tools/validate.py [DATE]`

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
