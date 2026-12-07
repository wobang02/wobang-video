VERDICT: APPROVED

# 검수: sangaji-counting-rods (조선 시대에도 계산기가 있었다고?) — 재검수(수정 회차 1)
검수일: 2026-12-07 / 대상: `renders/sangaji-counting-rods.mp4`(54.55초, 1636프레임), `public/episodes/sangaji-counting-rods/*`
FAIL 0건, WARN 7건. 이전 FAIL(explain① "5는 방향이 다른 막대 하나")은 해결됐다. 승인한다. 남은 WARN은 모두 이해나 사실 정확성에 영향을 주지 않는다. 청취 검수는 하지 않았다(3절). 업로드 전에 사람이 반드시 들어 봐야 한다.

## 0. 이전 FAIL과 수정 요청 처리 결과
| 이전 항목 | 처리 결과 | 근거 |
|---|---|---|
| FAIL: explain① "5는 방향이 다른 막대 하나" | **해결** | script.json, srt, voice.json 모두 "1~5는 막대 개수, 6부터는 / 방향이 다른 막대가 5예요." / say "일부터 오까지는 막대 개수, 육부터는 방향이 다른 막대가 오예요." |
| 요청 1 researcher: F2 정정 | **해결** | F2 = "1~5 막대 개수(5 = 다섯 개), 6~9 = 5짜리 막대 + 나머지". F9(세로형 6 = `⊤`, 가로형 6 = `⊥`)를 추가했다. 오개념 절과 '단순화하면 틀리는 부분'에 옛 오류를 적어 두었다. |
| 요청 2 writer: explain① 대사, twist① "몇일까요" | **해결** | twist① "막대 세 개는 무슨 수일까요?" / say도 같다. 모든 데이터 파일에서 "몇일·며딜"이 0건이다. 이전 음성 WARN(며딜 발음)도 사라졌다. |
| 요청 3 pixel-artist/animator: 1~5 표시 | **해결** | 렌더 프레임 640~820(15프레임 간격)과 790·800 원본 해상도 크롭을 직접 봤다. 1·2·3·4·5(세로 막대 5개, `num_v5.png`)가 차례로 놓인다. 그 옆에 `⊤`가 708f에 나타나고, 위 가로 막대만 깜박이며 "← 5"가 붙는다. 797f에 "5+1=6"이 나온다. |
| 요청 3(선택): twist 착지를 와이프 뒤로 | **해결** | 346~365f 연속 20장을 봤다. 막대 3개는 352/354/356f에 차례로 착지하고(착지할 때 흰색 번쩍임), 와이프 줄무늬는 화면 아래쪽에만 남는다. 착지 모습이 보인다. |
| 요청 4 sound-director: 효과음은 대사 밖 | **해결** | timeline.json을 직접 계산했다. 모든 sfx 구간(blip 3f, whoosh 10.5f, ding 12.9f)이 나레이션 구간(from ~ from+speechDur) 밖에 있다. 가장 빠듯한 곳은 twist blip 356~359f와 twist① 359f 시작이다(겹치지 않고 맞닿음). explain blip 797f는 explain① 끝 796f 직후, explain② 803f 전이다. |

## 1. 사실 — PASS
### 원문 직접 재확인 (이번 회차에 다시 열어 봄)
- S11 Wikipedia 'Rod calculus': "Two vertical rods represent 2, and so on, until 5 vertical rods, which represents 5." / "For number between 6 and 9, … a horizontal bar on top of the vertical bars represent 5." / "alternating vertical and horizontal form, with the units place in vertical form." → F2, F9(세로형 `⊤`), F3과 맞다.
- S12 theedkins 'Rod numbers': "So five is represented by five rods." / "The horizontal line isn't used until six, where it is combined with a vertical rod" → F2와 맞다.
- S1 한국민족문화대백과 '산가지': 자리마다 가로놓기·세로놓기를 번갈아 쓰고, 세로 = 일·백·만, 가로 = 십·천·십만이다. "0에 해당하는 자릿수의 수치는 비우고 표기하였다." "산학의 기본적인 계산방법으로 조선 말기까지 사용되었다." → F3, F5, F6과 맞다. 1~9 모양 설명은 없다(research.md의 기록과 같음).
- 출처 한계: F2와 F9는 여전히 보조 출처(Wikipedia 2건 + 개인 사이트)뿐이다. research.md도 이 한계를 적어 두었다. 서로 독립된 세 출처의 내용이 일치하므로 사실 판단에는 충분하다. Unicode 제안서 L2/04-227은 **미확인**이다.

### 대사 대조
| 대사 | F | 판정 |
|---|---|---|
| hook "조선 시대에도 계산기가 있었다고?" | — | PASS. 질문형이고 basics②가 바로잡는다 |
| basics① "네, 산가지라는 막대가 있었어요." | F1, F6 | PASS |
| basics② "기계 말고, 사람이 막대를 옮겨 셈하는 도구예요." | F1 | PASS |
| twist① "그런데 나란히 놓인 막대 세 개는 무슨 수일까요?" | F4 | PASS (새 문구) |
| twist② "3도, 12도, 21도, 111도 될 수 있어요." | F4 | PASS |
| explain① "1~5는 막대 개수, 6부터는 방향이 다른 막대가 5예요." | F2, F9 | PASS (새 문구). 숫자는 1~9뿐이므로 "6부터는"은 6~9를 뜻하며 사실과 맞다. 화면의 `⊤`(세로형 6)와 "5+1=6"도 맞다 |
| explain② 자리마다 세로·가로 번갈아 | F3, F4 | PASS |
| explain③ 일·백 세로, 십·천 가로 | F3 | PASS |
| explain④ 0은 기호 없이 비워 뒀어요 | F5 | PASS |
| explain⑤ 번갈아 바뀌니 빈자리가 잘 보였죠 | F5 | PASS |
| answer① 자릿값을 막대 방향으로 구별 | F3 | PASS. 방향이 '값'을 정한다고 말하지 않는다 |
| answer② 0은 빈자리로 | F5 | PASS |
| ending | — | 고정 문구 |

- 수 배열(렌더 프레임 재확인): 3, 12, 21, 111(말풍선 + 셈판), 302(세로3/빈칸/세로2), 2026(가로2/빈칸/가로2/`⊤`), 방향표(천 가로/백 세로/십 가로/일 세로) 모두 이전과 같고 맞다. PASS.
- 금지 표현: script.json, subtitles.srt, scenes.json, timeline.json, voice.json을 grep해 "발명", "산판", "0이 없", "영이 없", "몇일", "며딜"을 찾았다. 0건이다. 단일출처 사실(F7·F8, 14cm, 소장품)은 대사에 없다. PASS.

## 2. 자막 — PASS (WARN 1, 이전 WARN 유지·확대)
- subtitles.srt 13개 cue와 script.json `text` 13개가 줄바꿈까지 일치한다(스크립트로 비교). 모두 2줄이다. 강조어 `hl`은 모두 본문에 있다. 오탈자와 띄어쓰기 오류는 없다.
- 이전 WARN "몇일까요"는 해결됐다.
- WARN(유지): 한 줄이 15자를 넘는 줄이 4개다. explain② 2행 17자, twist① 2행 16자(새로 생김), explain① 1행 16자(새로 생김), answer① 2행 16자. 렌더 프레임에서는 모두 자막 상자 안에 잘리지 않고 들어간다.

## 3. 음성 — PASS (청취 검수 미실시)
- say와 자막의 뜻이 같다. 숫자는 한글로 풀었다("일부터 오까지", "육부터는", "오예요", "삼도, 십이도…", "영은").
- 이전 WARN "며딜까요" 발음 문제는 문구를 바꿔 없어졌다.
- 실제 발음, 억양, 쉼표에서 끊어 읽기는 들을 수 없어 **청취 검수를 하지 않았다**. 특히 "육부터는"(→[육뿌터는])과 "오예요"가 자연스럽게 들리는지 사람이 들어 봐야 한다.

## 4. 그래픽 — PASS (WARN 3)
렌더에서 뽑은 프레임으로 직접 봤다: 2초 간격 28장, twist 346~365f 연속 20장, explain① 640~820f 13장, 790·800f 원본 해상도 크롭. `qa/*.png` 6장은 qa.py로 다시 만들어졌다.
- 브랜드 고정 요소: "교과서 너머" 로고, EXP 바, 누리 이름표가 붙은 자막 상자, 엔딩(KNOWLEDGE +1 → 획득한 지식 카드 → 누리 → "오늘도 교과서 너머로!")이 모두 있다. PASS.
- 새 에셋 `num_v5.png`: 세로 막대 5개가 1~4와 같은 픽셀 스타일로 또렷하게 보인다. 겹침과 잘림이 없다.
- WARN(새로 생김): explain①의 "5+1=6"이 797f에 나와 약 0.6초(817f 페이드 시작)만 보인다. 그 사이 803f부터는 다음 자막 "그리고 자리마다…"가 시작된다. `⊤` 아래에 "6" 라벨이 따로 없어서, 이 짧은 순간이 `⊤`가 6이라는 유일한 시각 단서다. 대사 "육부터는"(708f에 `⊤` 등장)이 이를 보완하므로 이해에 큰 지장은 없다. 선택 사항: animator가 "5+1=6"을 약 760f(대사 중)로 앞당긴다.
- WARN(새로 생김): explain① 줄이 화면 양끝에 가깝다. "1" 라벨과 첫 막대는 왼쪽에서 약 24px, 오른쪽 "5" 라벨은 오른쪽 끝에서 약 30px 떨어져 있다. 잘리지는 않는다. 위치가 화면 위쪽(약 500~560px)이라 쇼츠 오른쪽 버튼 영역과는 겹치지 않는다.
- WARN(유지): 엔딩 "KNOWLEDGE +1" 뒤로 배경이 비친다. 외곽선 덕분에 읽히며, 엔진 공통 연출이다.
- 이전 WARN "twist 착지가 와이프에 가림"은 해결됐다(0절).
- 팔레트: 새 에셋 `num_v5.png`는 이번 회차에 픽셀 단위로 PAL과 대조하지 않았다(**미확인**). 렌더에서는 기존 막대와 같은 색으로 보인다.

## 5. 기술 — PASS
`python tools/qa.py sangaji-counting-rods`를 직접 실행했다. 결과는 TECH QA: PASS.
mp4 / H.264 / AAC / 1080×1920 / 30fps / 54.55s(45~55) / yuv420p / -16.67 LUFS / true peak -3.81 dBTP / 나레이션 싱크 최대 지연 0ms(13줄) / 프레임 1636 = timeline 1636 / 나레이션 겹침 없음 / 고정 엔딩 문구 / srt 13 cue / 에셋 전부 존재.
- 효과음이 대사 밖에 있는지는 0절에서 따로 계산해 확인했다. PASS.

## 6. 라이선스 — PASS (WARN 1, 유지)
- 폰트: Galmuri11-Bold, Pretendard-ExtraBold(SIL OFL 1.1). 이번 회차에는 라이선스 원문을 다시 열지 않았다. 폰트 폴더에도 OFL 텍스트 파일이 따로 없다(STYLE_GUIDE 기재로만 확인).
- BGM·효과음: `tools/chiptune.py`로 자체 합성했다. PASS.
- WARN(유지): TTS(edge-tts `ko-KR-SunHiNeural`)의 상업적 이용 조건은 **미확인**이다. 수익화 전에 사람이 확인하거나 상업 라이선스 TTS로 바꿔야 한다.

## 7. 문서 정합성 — WARN 1
- WARN: storyboard.md의 효과음 절이 옛 값이다. 표에는 twist blip 348/351/354, 59행에는 "sound-director 재계산 필요(explain off 5.27 → 5.03)"가 남아 있다. 실제 timeline.json은 twist 352/354/356, explain 797f로 이미 고쳐져 있다. 렌더에는 영향이 없다.

## 남은 WARN 요약
1. 자막 한 줄 15자 초과 4줄(유지·확대)
2. "5+1=6"이 대사 뒤에 0.6초만 보임(새로 생김, 선택 수정)
3. explain① 줄이 화면 양끝에 가까움(새로 생김)
4. 엔딩 배경 비침(유지, 엔진 공통)
5. TTS 상업 라이선스 미확인(유지)
6. storyboard.md 효과음 표가 옛 값(새로 생김)
7. F2·F9가 보조 출처에만 의존함(research.md에 명시. Unicode 제안서 미확인)

## 수정 요청 (모두 선택, 승인 조건 아님)
- **animator**: explain① "5+1=6" 등장 시점을 대사 안(약 760f, 장면 기준 약 125f)으로 앞당기고 장면 끝까지 유지한다. 원하면 1~5 줄을 안쪽으로 약 20px 옮긴다.
- **sound-director / writer**: storyboard.md 효과음 절과 표를 timeline.json의 현재 값(twist 352/354/356, explain 797/918/1051/1164/1276)으로 고치고, 59행 "재계산 필요" 문구를 지운다.
- **사람**: 업로드 전에 청취 검수를 하고 TTS 상업 이용 조건을 확인한다.

업로드하지 않았다. 업로드는 사용자 승인 후 사람이 직접 한다.
