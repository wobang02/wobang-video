VERDICT: APPROVED

# 검수: cold-heat-flow (열처럼 차가운 기운도 이동한다?)
검수일 2026-12-04. 렌더 `renders/cold-heat-flow.mp4` (51.60s, 1548f)

| 항목 | 판정 |
|---|---|
| 1. 사실 | PASS |
| 2. 자막 | PASS |
| 3. 음성 | PASS (청취 검수 필요) |
| 4. 그래픽 | PASS (WARN 2) |
| 5. 기술 | PASS (WARN 1, 알려진 사항) |
| 6. 라이선스 | WARN (edge-tts) |

FAIL은 없다. WARN만 남아 승인한다. 사유는 항목별로 적었다.

## 1. 사실: PASS
대사 13개(사실 대사 10개)의 F번호를 research.md와 대조했다. 모두 맞다.

| 대사 | F | 판단 |
|---|---|---|
| basics② 열은 저절로 온도가 높은 쪽에서 낮은 쪽으로 | F1 | '저절로' 조건이 있다. PASS |
| twist① 냉기가 손에 오는 것 같죠? / ② 차가움도 옮겨 다니는 걸까요? | F3 | 질문·느낌 형태다. 오개념을 사실로 말하지 않는다 |
| explain① 옮겨 가는 건 차가움이 아니라 열 | F3 | S8, S9의 과학적 관점과 같다 |
| explain② 손의 열이 금속으로 빠져나가는 | F4 | 방향 맞음 |
| explain③ 금속은 열을 잘 전해서 손의 열을 빨리 가져가요 | F4 | 전도 속도 차이로 설명. '금속이 원래 더 차갑다'고 하지 않는다. 화면에서도 금속·나무 온도계를 같은 높이로 둠 |
| explain④ 냉장고도 차가움을 넣지 않고 안의 열을 밖으로 꺼내요 | F7 | '열을 없앤다'가 아니라 '밖으로 꺼낸다'. PASS |
| explain⑤ 열은 저절로는 거꾸로 못 가서 전기를 써서 옮겨요 | F2, F8 | 클라우지우스 표현 + 일(전기) 필요. 정확 |
| answer① 저절로 옮겨 가는 건 따뜻한 쪽의 열 | F1, F2 | '저절로' 있음 |
| answer② 차갑게 느껴지는 건 열이 빠져나가서 | F3, F4 | PASS |

요청받은 점검 항목:
- **조건 없는 "항상 고온→저온"**: 대사·음성에 없다. 열의 방향을 말하는 대사 3개(basics②, explain⑤, answer①)에 모두 '저절로'가 붙는다. 화면 라벨 한 곳은 4번 G1(WARN) 참고.
- **"냉기는 존재하지 않는다" 과잉 단정**: 없다. '냉기'는 twist에서 일상어 느낌("~같죠?")으로만 쓰고, explain①은 "옮겨 가는 건 차가움이 아니라 열"로 이동하는 실체만 바로잡는다. 찬 공기·바람·냉장고 문 열기 장면이 없어 "찬 공기가 안 움직인다"로 들릴 여지가 없다.
- **금속 vs 나무**: S10 원문 "steel feels colder than wood because its thermal conductivity is much higher … conducts energy away from your finger faster"와 일치.
- **냉장고/에어컨**: 대본은 냉장고만 다룬다(에어컨 언급 없음). "안의 열을 밖으로", "전기를 써서 옮겨요" 모두 S1, S5와 일치.
- **교과 표기**: 화면 칠판 "5학년 '온도와 열'", 음성 "오학년 과학". 학기, 2022 단원명('열과 우리 생활'), 성취기준 코드 모두 없다. PASS.
- 단일출처 F5(뜨거운 금속), F6(얼음)는 쓰지 않았다.

출처 원문을 직접 열어 다시 확인한 것(4건):
- **S1 HyperPhysics 제2법칙**: "Energy will not flow spontaneously from a low temperature object to a higher temperature object.", "the net transfer will be from the hot object to the cold object in any spontaneous process.", "Work is required to transfer net energy to the hot object." → basics②, explain⑤, answer①.
- **S10 HyperPhysics Steel and Wood**: 0 °C에서 강철이 더 차갑게 느껴지는 이유가 열전도율, 100 °C에서는 강철이 더 뜨겁게 느껴짐 → explain②③.
- **S5 Penn State EGEE 102**: 냉장고는 "heat mover", "making things cold"처럼 보이지만 물리적으로는 반대, 안의 열을 더 따뜻한 방으로 내보냄, 역방향 이동은 일이 필요하고 그 일은 "requires electricity" → explain④⑤. (가져오기 도구가 일부 문장을 요약해서 보여 줘서 research.md 인용문의 글자 하나하나까지는 대조하지 못했다. 내용은 일치.)
- **S8 Ohio State Beyond Penguins**: 오개념 "Cold is transferred from one object to another" ↔ "Heat moves from the warmer object to the cooler object." → twist, explain①.

참고(수정 불필요): answer① "따뜻한 쪽의 열"은 차가운 물체에는 열(에너지)이 없다는 오개념(S14 "Cold objects do not possess heat")으로 읽힐 여지가 아주 조금 있다. 하지만 알짜 이동을 쉽게 말한 표현이고 research.md '단순화해도 되는 부분' 안에 든다.

## 2. 자막: PASS
- `subtitles.srt` 13개 큐가 script.json의 text 13개와 글자 하나까지 같다(줄바꿈 위치 포함). 모두 2줄 이하.
- 오탈자·띄어쓰기 오류 없음("옮겨 가는", "빠져나가서예요", "걸까요" 모두 맞음). 가장 긴 줄은 "열은 저절로 온도가 높은 쪽에서"(17자)인데 basics 스틸에서 상자 안에 잘리지 않고 들어간다.
- 강조는 대사마다 1~2개이고 핵심어(저절로, 저절로는, 전기, 잘 전해서, 안의 열, 빠져나가는)에 들어갔다. hook의 "차가운 기운", twist의 "냉기"·"차가움"은 질문 대상 단어라서 적절하다.

## 3. 음성: PASS (청취 검수 필요)
- voice.json `say` 13개가 자막과 뜻이 같다. 숫자는 basics① "오학년"으로 한글로 풀어 썼다. 다른 숫자는 없다.
- edge-tts ko-KR-SunHiNeural, +12%. 실제 발음(특히 "오학년", "빠져나가서예요")은 들어 보지 못했다 → **청취 검수 필요**.

## 4. 그래픽: PASS (WARN 2)
`qa/*.png` 6장과 렌더에서 0.4초 간격으로 뽑은 프레임 약 120장(3.6~48.5s)을 직접 봤다.

열 입자·화살표 방향(요청 점검):
- basics: 열 입자가 왼쪽 뜨거운 컵(빨강 온도계)에서 오른쪽 차가운 컵으로만 이동하고, 두 온도계가 중간 높이로 모이면 입자가 사라진다. 라벨 "저절로", "높은 온도 → 낮은 온도". PASS
- twist: 반투명 점선 눈송이가 막대 쪽에서 손 쪽으로 한 번 다가온다(13.7~15.3s). 스토리보드대로 '느낌' 연출 1회. 이어서 explain①에서 빨간 X로 지운다. PASS
- explain②: 물결 화살표와 입자 모두 손 → 금속. 손 색이 옅어진다. PASS
- explain③: 금속·나무 모두 손 → 막대 방향, 금속 쪽이 더 많고 빠름. 두 온도계 같은 높이. PASS
- explain④: 입자가 냉장고 안 → 뒤쪽 방열판 → 바깥(부엌). 눈송이·찬 공기 연출 없음. PASS
- explain⑤: 전기 켜지기 전(35.6~37.6s) 입자가 언덕을 조금 오르다 미끄러져 내려온다. 혼자 올라가지 못하는 연출이라 의도와 맞다. 플러그·번개가 켜진 뒤(38.0s~)에만 점선을 따라 '따뜻한 곳'까지 올라간다. 예외 조건 충족. PASS
- hook의 눈송이 ⇄ 불꽃 양방향 화살표는 질문("이동할까요?") 장면이라 허용.

- **WARN G1 (answer 체크리스트 라벨)**: 첫 줄이 "열: 따뜻한 쪽 → 차가운 쪽"으로 '저절로'가 빠졌다. 스토리보드는 "저절로: 따뜻한 쪽 → 차가운 쪽"이었다. 같은 순간 나레이션이 "저절로 옮겨 가는 건…"이라 영상 안에서는 오해 소지가 작지만, 캡처되면 조건 없는 단정으로 읽힌다. 바로 앞 explain⑤가 냉장고 예외를 보여 줘서 FAIL로 보지는 않았다.
- **WARN G2 (answer 화살표)**: 철봉 위 물결 화살표(44.5s~)가 누리에서 철봉 쪽(→)을 가리키지만, 누리가 철봉을 잡지 않아 무엇에서 무엇으로 가는지 분명하지 않다. 스토리보드의 "누리가 철봉을 다시 잡고"가 빠졌다. 방향 자체(사람 → 금속)는 맞다.
- 겹침·잘림 없음. 픽셀은 nearest 확대로 선명하다. 브랜드 고정 요소(좌상단 로고, EXP 바, 누리 이름표 자막 상자, ending KNOWLEDGE +1·지식 카드·"오늘도 교과서 너머로!") 모두 있다. 누리가 모든 장면에 나온다.

## 5. 기술: PASS (WARN 1)
`python tools/qa.py cold-heat-flow`를 직접 실행: TECH QA PASS.
- h264 / aac / 1080×1920 / 30fps / yuv420p / 51.60s
- -16.93 LUFS, true peak -5.67 dBTP
- 나레이션 싱크 worst lag 0ms (13줄), 프레임 수 1548 = timeline, 나레이션 겹침 없음, 큐 13개 = 대사 13개, 에셋 모두 존재
- **WARN (알려진 사항)**: explain 19.2s(목표 18), answer 39.8s(목표 38), ending 47.6s(목표 46)로 약 1.2~1.8초 늦다. 총 길이는 45~55초 범위 안이라 허용.

## 6. 라이선스: WARN
- 폰트: Galmuri11 Bold, Pretendard ExtraBold 모두 SIL OFL 1.1(STYLE_GUIDE 기준). 라이선스 원문 파일은 이번에 열어 보지 않았다.
- BGM·효과음: `public/brand/audio/*.wav`는 `tools/chiptune.py` 자체 합성. 이 에피소드는 엔진 기본음 외에 blip, ding만 쓴다. PASS
- TTS: edge-tts(ko-KR-SunHiNeural). 공식 상업 라이선스가 아니어서 상업 이용 조건이 불명확하다. 수익화 전에 상업 이용이 허가된 TTS로 바꿔야 한다. 이전 에피소드와 같은 WARN.

## 수정 요청 (승인 조건 아님, 다시 렌더할 때 반영 권장)
- **animator / pixel-artist**: answer 체크리스트 첫 줄을 "저절로: 따뜻한 쪽 → 차가운 쪽" 또는 "열은 저절로 따뜻한 → 차가운 쪽"으로 바꾼다(G1). 이번 렌더를 다시 할 때는 이 수정을 가장 먼저 반영한다.
- **animator**: answer에서 누리가 철봉을 잡은 뒤 손 → 철봉 화살표가 나오게 하거나, 화살표를 뺀다(G2).
- **사람(청취)**: 업로드 전에 발음과 BGM 밸런스를 들어서 확인한다.

## 미확인
- 실제 청취(발음, BGM 밸런스)
- S2, S3, S4, S6, S7, S9, S11~S16은 다시 열지 않았다(대본 사실은 다시 연 S1, S5, S8, S10으로 모두 뒷받침된다).
- 폰트 라이선스 원문 파일
- 업로드는 하지 않았다. 사용자 승인 뒤에 사람이 직접 한다.

## PD 후속 조치 (검수 후)
- G1 해결: answer 체크리스트 라벨을 "저절로: 따뜻한 쪽 → 찬 쪽"으로 고쳐 다시 렌더했다. TECH QA PASS(51.60s, 싱크 0ms). 44초 프레임에서 라벨이 판 안에 들어가고 읽히는 것을 확인했다.
