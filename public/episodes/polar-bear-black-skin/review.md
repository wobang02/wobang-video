VERDICT: APPROVED

# 2차 검수 (2026-12-10): 1차 FAIL 해결, 승인
animator가 `--from timeline`으로 다시 렌더했다(renders/polar-bear-black-skin.mp4, 18:44). 대사와 TTS는 바뀌지 않았다.

- `python tools/qa.py polar-bear-black-skin`를 다시 직접 실행했다. TECH QA: PASS. 51.14초이고, 다른 항목도 1차와 같다.
- **그래픽 FAIL 해결 → PASS**: scenes.json answer 체크리스트 3줄이 `font: sans`, size 12, color `N`으로 바뀌었다. 렌더 44초와 46초 프레임을 원본 해상도(1080×1920)로 잘라 봤다. "+ 털: 투명", "+ 피부: 검은색", "+ 하얀 이유: 빛이 흩어져서"가 모두 바르게 읽힌다. 판 밖으로 나가거나 겹치는 글자도 없다.
  - WARN(남은 사항): 엔진의 검은 외곽선(textShadow) 때문에 글자가 두껍게 보이고, 쌍점이 "::"처럼 겹쳐 보인다. 읽는 데는 문제가 없다. 엔진 공통 동작이라 이번 에피소드에서는 고치지 않는다.
- **F-W2 해결**: explain_4 라벨이 "빛이 피부까지?"로 바뀌었다(36초 프레임 확인). 나레이션에 없는 어려운 말이 화면에서 사라졌다.
- **knowledge 마침표 해결**: script.json과 timeline.json이 모두 "털 속에서 빛이 흩어져 하얗게 보인다."이다. 엔딩 50초 프레임의 카드에도 두 줄 모두 마침표가 있다.
- qa/*.png 6장은 18:45에 새로 생성됐다. 새 렌더 프레임(36, 42, 44, 46, 50초)에서 브랜드 고정 요소, 자막 상자, 강조색을 다시 확인했다. 이상 없다.

승인 사유(남은 WARN): twist_0 "발바닥"(→ "발바닥 살" 권장), explain_4의 "틀렸대요"(허용, 근거를 드러내는 표현 권장), 곰 다리와 bear_face 잘림 모양, 체크리스트 외곽선이 두꺼운 점, edge-tts 상업 이용 조건(채널 공통). 모두 사실 오류나 브랜드 위반이 아니다.
남은 미확인: 실제 나레이션 발음(청취 검수 필요). 업로드는 사용자 승인 뒤 사람이 직접 한다.

---

# 1차 검수 기록 (VERDICT: REJECTED, 아래 내용은 당시 그대로)

# 검수: polar-bear-black-skin (북극곰의 피부는 사실 검은색이라고?)
검수일: 2026-12-10 / 영상: `renders/polar-bear-black-skin.mp4` (51.14초, 1534프레임)

반려 사유: 그래픽 FAIL 1건. answer 장면 체크리스트 3줄의 글자가 뭉개져서 다른 글자로 읽힌다(curling-spirit 1회차와 같은 증상). 사실, 자막, 음성, 기술 항목은 통과했다. scenes.json 라벨 설정만 고쳐 `--from render`로 다시 렌더하면 된다.

| 항목 | 판정 |
|---|---|
| 1. 사실 | PASS (+ WARN 2) |
| 2. 자막 | PASS (+ WARN 1) |
| 3. 음성 | PASS (실제 발음은 청취 검수 필요) |
| 4. 그래픽 | **FAIL** 1 + WARN 3 |
| 5. 기술 | PASS |
| 6. 라이선스 | PASS (+ WARN 1: TTS) |

## 1. 사실
대사 13개를 research.md F번호와 하나씩 대조했다.

| 대사 | F | 판정 |
|---|---|---|
| hook "북극곰 피부가 검은색이라고?" | F1 | PASS |
| basics_0 "북극곰은 하얀 털로 덮여 있죠." | F1 | PASS. 겉보기 묘사라 문제없다 |
| basics_1 "그런데 털 아래 피부는 검은색이에요." | F1 | PASS (UAF S2 "uniformly black" 원문 확인) |
| twist_0 "털이 없는 코와 발바닥에서 검은 피부가 보여요." | F1 | WARN, 아래 F-W1 |
| twist_1 "피부가 검은데, 털은 왜 하얗게 보일까요?" | F2, F4 | PASS |
| explain_0 "사실 북극곰 털에는 색소가 없어요." | F2 | PASS (S2 "does not contain pigment", S5 "pigment free" 원문 확인) |
| explain_1 "털 한 올을 보면 색 없이 투명해요." | F2 | PASS (S5 "transparent", S9 "translucent" 원문 확인) |
| explain_2 "게다가 겉털은 속이 비어 있어요." | F3 | PASS. '모든 털'이라고 하지 않고 '겉털'로 한정했다 |
| explain_3 "털 속 빈 공간에서 빛이 이리저리 흩어져 되돌아와요." | F4 | PASS (S5 "hollow core that scatters and reflects visible light" 원문 확인). '거울 반사'로 오해할 표현이 없다 |
| explain_4 "투명한 털이 햇빛을 피부로 보낸다는 말은 틀렸대요." | F5, F6 | PASS, 아래 판단 2 |
| answer_0 "정리하면, 북극곰 털은 투명하고 피부는 검은색이에요." | F1, F2 | PASS |
| answer_1 "털 속에서 빛이 흩어져서 하얗게 보이는 거예요." | F4 | PASS |
| ending | - | PASS |

원문으로 직접 재확인한 출처 4개:
- S2 UAF facts: "Polar bear skin is uniformly black." / "does not contain pigment." / "does not behave like a fiber optic, either in the ultraviolet or in the visible spectrum."
- S5 NOAA 캡션: "pigment free and transparent with a hollow core that scatters and reflects visible light"
- S7 UAF Geophysical Institute: 광섬유 가설은 "did not test the theory", 측정값 "less than .001 percent of red light and less than a trillionth of the violet light". 대본에 수치를 쓰지 않아 빨간빛/보랏빛을 섞을 위험이 없다.
- S9 SeaWorld: "black skin color is readily apparent on the nose, eyes, lips and footpads" / "appears white ... but is really translucent"

금지 사항 확인: '적응', '진화', '산란'은 script.json, scenes.json, subtitles.srt, voice.json 어디에도 없다. 피부색의 이유(가설)는 말하지 않아 광섬유 반박과 모순되지 않는다. F8(생체모방)은 쓰지 않아 velcro-burdock과 겹치지 않는다. 낚시성 표현 없음.

### writer 판단 요청 1: basics 첫 대사에서 교과 단원 연결 문구를 뺀 것 → 허용(PASS)
- STYLE_GUIDE의 basics 목표는 "초등학교에서 배운 기초 지식"이지 단원명 표기가 아니다. 단원명을 반드시 말하라는 규칙은 없다.
- 지난 승인작 antarctic-fish-antifreeze(같은 [4과02-02])도 대사에 단원명을 넣지 않았다.
- research.md에서 2015 개정 단원 위치는 확인하지 못했고, 2022 성취기준도 고시 원문 전재 페이지로만 확인했다. 대사에 학년·단원을 넣지 않은 쪽이 더 안전하다.
- "북극곰은 하얀 털로 덮여 있죠"는 '동물의 생김새' 관찰과 이어지는 기초 상식이라 basics 역할은 한다.
- 대신 교과 연결은 업로드 문구에 research 제안 그대로 "초등 3~4학년 과학 '동물의 생활'(2022 개정)과 연결"로만 적는다(copywriter).

### writer 판단 요청 2: explain 마지막 "틀렸대요"(전언형) → 허용(PASS)
- F5는 교차검증됐고 S15는 "thoroughly debunked"라고 쓴다. 내용상 단정해도 되는 사실이다.
- 그래도 전언형 '-대요'는 '과학자들의 실험으로 밝혀진 것'을 전한다는 뜻이라 사실을 약하게 만들지 않는다. 의심을 표현하는 어미도 아니다. 해요체 규칙에도 맞는다.
- 다만 '누가 확인했는지'가 빠져 있다. 더 낫게 하려면 "실험해 보니 틀린 말이었어요"처럼 근거(F6 실험)를 드러낼 수 있다. 필수 수정은 아니다. 고치면 TTS를 다시 만들어야 하므로 이번 반려에서 함께 고칠지는 writer가 정한다.

### WARN
- **F-W1 (twist_0 "털이 없는 ... 발바닥")**: 출처(S9)는 "footpads", 곧 발바닥의 볼록한 살(패드)이다. 북극곰은 패드 사이와 둘레 발바닥에 털이 나 있다(이 부분은 research.md에 없고 이번에 원문으로 확인하지 못했다. 일반적으로 알려진 내용). "털이 없는 발바닥"은 발바닥 전체에 털이 없다는 뜻으로 들릴 수 있다. 화면(paw.png)은 흰 털 사이 검은 패드를 정확히 그려서 오해는 작다. 다음에는 "코와 발바닥 살"처럼 쓰는 편이 정확하다.
- **F-W2 (explain_4 화면 라벨 "광섬유 털?")**: 나레이션은 '광섬유'를 말하지 않아서 3~4학년에게는 설명 없는 낯선 단어가 화면에만 나온다. "빛이 피부까지?" 같은 쉬운 말이 낫다.

## 2. 자막: PASS (+ WARN 1)
- subtitles.srt 13개 큐의 문장과 줄바꿈이 script.json과 완전히 같다. 모두 2줄 이하이고 오탈자나 띄어쓰기 오류는 없다.
- 강조(hl) 단어는 모두 text 안에 있고 대사당 1~2개다. 렌더 프레임에서도 노랑으로 표시된다.
- 가장 긴 줄은 "정리하면, 북극곰 털은 투명하고"(17자)로 권장 15자보다 조금 길지만 상자 안에 들어간다(41초 프레임 확인).
- **WARN (knowledge 카드)**: 엔딩 카드 1줄은 "검다."로 마침표가 있고 2줄 "하얗게 보인다"는 마침표가 없다. 둘을 맞춘다.

## 3. 음성: PASS
- voice.json `say` 13개가 자막과 같은 문장이다(줄바꿈만 공백). 숫자와 기호가 없어 풀어 쓸 것이 없다.
- 엔진 edge-tts, ko-KR-SunHiNeural, +12%로 채널 고정값과 같다.
- 실제 발음(특히 "겉털", "흩어져", "틀렸대요")은 들을 수 없었다. **청취 검수 필요**.

## 4. 그래픽: FAIL
qa/*.png 6장과 렌더에서 직접 뽑은 프레임 10장(5, 12.5, 20.5, 24, 27, 31, 39, 41, 44.5, 46초)을 봤다.

- **FAIL (answer 체크리스트, 약 39~47초)**: 흰 종이 판(checklist.png) 위에 흰색(`W`) 픽셀 글꼴 11px 글자를 엔진의 검은 외곽선으로 그려서 획이 뭉개진다. 원본 해상도(qa/answer.png)를 잘라 보니 "털"이 "덛"처럼, "흩어져서"가 덩어리로 보인다. 결론을 정리하는 화면이라 읽혀야 한다. curling-spirit 1회차에서 같은 이유로 FAIL을 냈고 라벨 설정 변경으로 해결했다.
- 통과한 부분: 모든 장면에 "교과서 너머" 로고, EXP 바(차오름), "누리" 이름표 자막 상자, ▼ 표시가 있다. 엔딩에 ★, KNOWLEDGE +1, "획득한 지식" 카드(script의 knowledge와 같은 문장), 환호하는 누리, "오늘도 교과서 너머로!"가 있다. 누리 원본 변형 없음. 자막 상자와 겹치거나 화면 밖으로 잘린 요소는 없다. 픽셀은 nearest 확대로 선명하다. twist의 코 링 강조와 검은 패드, explain의 털 단면(가운데 빈 원), 빛 흩어짐 점선, 광섬유 털에서 빛이 사라지는 연출은 대사와 맞다.
- **WARN**: 곰 다리가 회색 직사각형 블록이고 다리 사이가 네모로 비어 있어 책상처럼 보인다. 뜻 전달에는 문제없다.
- **WARN**: twist 확대 얼굴(bear_face.png)의 왼쪽 아래가 회색 사각형으로 반듯하게 잘려 있다.
- **WARN**: explain_4 라벨 "광섬유 털?" (1절 F-W2).

## 5. 기술: PASS
`python tools/qa.py polar-bear-black-skin`를 직접 실행했다. TECH QA: PASS.
- mp4, H.264, AAC, yuv420p, 1080×1920, 30fps
- 51.14초(45~55초 범위), 프레임 1534 = timeline 1534
- -16.71 LUFS, true peak -6.08 dBTP
- 나레이션 싱크 최대 지연 0ms(13줄), 나레이션 겹침 없음, 고정 엔딩 대사 있음, SRT 13큐 = 대사 13개, 에셋 모두 있음

## 6. 라이선스: PASS (+ WARN 1)
- 폰트: public/brand/fonts의 Galmuri11 Bold와 Pretendard ExtraBold, 둘 다 SIL OFL 1.1(STYLE_GUIDE 기준. 이번에 라이선스 원문 파일은 다시 열지 않았다).
- BGM과 효과음: public/brand/audio의 bgm, blip, ding, powerup, whoosh는 tools/chiptune.py 자체 합성 음원이다.
- 그림: 모든 에셋은 art.py로 생성된다. 외부 이미지 없음.
- **WARN**: edge-tts는 상업적 이용 조건이 명확하지 않다. 수익화 전에 상업 라이선스 TTS로 바꿔야 한다(채널 공통 사항).

## 수정 요청
1. **animator (필수, FAIL 해결)**: scenes.json answer 체크리스트 텍스트 3개("+ 털: 투명", "+ 피부: 검은색", "+ 하얀 이유: 빛이 흩어져서")를 흰 판 위에서 읽히게 바꾼다. 예: `"font": "sans"`, `"size": 12`, 색을 진한 색(`N` 또는 `K`)으로 한다. 같은 김에 explain_4 라벨 "광섬유 털?"을 "빛이 피부까지?"처럼 쉬운 말로 바꾼다(권장). 그다음 `python tools/produce.py polar-bear-black-skin --from render`로 다시 렌더하고, 42~46초 프레임을 원본 해상도로 확인한다.
2. **writer (권장)**: knowledge 2줄의 마침표를 맞춘다(예: "털 속에서 빛이 흩어져 하얗게 보인다."). 다음 수정 기회가 있으면 twist_0 "발바닥"을 "발바닥 살"로, explain_4를 근거가 드러나는 표현("실험해 보니 틀린 말이었어요")으로 바꾸는 것을 검토한다. 대사를 바꾸면 `--from tts`부터 다시 돌린다.
3. **pixel-artist (선택)**: bear.png 다리 모양과 bear_face.png 왼쪽 아래 잘림을 다듬는다.
4. **copywriter (다음 단계 주의)**: 교과 연결은 "초등 3~4학년 과학 '동물의 생활'(2022 개정)과 연결"까지만 쓴다. '적응', '진화', "피부가 햇빛을 흡수하려고" 같은 단정은 쓰지 않는다.

## 미확인
- 실제 나레이션 발음(청취 검수 필요).
- 북극곰 발바닥에 털이 있다는 점은 일반 지식으로 판단했고 출처 원문으로는 확인하지 않았다.
- S1, S3, S4, S6, S8, S10~S16 원문은 이번에 다시 열지 않았다(대본이 쓰는 사실은 S2, S5, S7, S9로 모두 확인됨).
- 업로드는 하지 않았다.
