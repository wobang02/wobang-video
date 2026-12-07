VERDICT: APPROVED

# 검수: banana-curve (바나나가 휘어 있는 이유는?)
검수일: 2026-12-07 / 영상: `renders/banana-curve.mp4` (52.31초)
FAIL 없음. WARN 6건이 있지만 모두 사실 오류나 브랜드 위반은 아니다. 승인 사유는 맨 아래에 적었다.

## 요약
| 항목 | 판정 |
|---|---|
| 1. 사실 | PASS (WARN 2: research 출처 보강, 지식 카드 범위) |
| 2. 자막 | PASS |
| 3. 음성 | PASS (텍스트 기준) / 청취 검수 미실시 |
| 4. 그래픽 | PASS (WARN 2: twist 확대 창 겹침, explain⑤ "=" 기호) |
| 5. 기술 | PASS |
| 6. 라이선스 | WARN (edge-tts 상업 이용 조건 불명확) |

## 1. 사실 — PASS
### 원문 재확인 (직접 열람)
| 출처 | 확인한 원문 | 대사 |
|---|---|---|
| S2 ProMusa banksii | "Fruits usually strongly negatively geotropic and rigidly erect", "Bunch typically hanging approximately diagonally downwards", 씨 "up to 400" | explain_2·3, 오개념(씨) 확인 |
| S3 Purdue/Morton | "terminal spike shooting out from the heart in the tip of the stem", "In some types the inflorescence remains erect but generally, shortly after opening, it begins to bend downward", "the stalk droops with the weight until the bunch is upside down", "Female flowers occupy the lower 5 to 15 rows; male flowers are borne in the upper rows", "large herb" | explain_0, twist_0, explain_1 |
| S7 Genesys 품종 기술 기준 | Fruit position: Curved towards stalk / Parallel / Curved upward / Perpendicular / Pendant. Bunch position: Hanging vertically ~ Erect | answer_1 |
| **(보강) OGTR *The Biology of Musa L. (banana)* Version 1 (2008)** | "the peduncle ... emerges upwards through the centre of the pseudostem before bending down under the weight of the developing spike", "These bracts open in sequence (1 per day) from base to tip, becoming reflexed", 그림 8 설명 "fruits developing from the female flowers and starting to reflex (turn upwards)", 본문 "They are negatively geotropic and turn upwards as they develop" | explain_0·1·2·3, answer_0 |

- OGTR 공식 서버(2023 PDF, 2025 DOCX)는 이번에도 응답 시간 초과였다. 같은 문서의 Version 1(2008) 사본을 제3자 사이트(bangladeshbiosafety.org)에서 받아 pdftotext로 원문을 확인했다. 표지에 "Office of the Gene Technology Regulator, Version 1: January 2008"이 있다. 최신판에서 문장이 바뀌었는지는 미확인이다.
- 결과: F4의 근거가 약했던 이유는 S2가 야생 아종(banksii) 기재이고 S5가 위키백과였기 때문이다. OGTR은 재배 바나나를 다루는 정부 문서이고, 열매가 "음성 굴지성이며 자라면서 위로 돈다"고 직접 쓴다. 그래서 "우리가 흔히 먹는 바나나는 중력 반대쪽으로 자라서 휘어요"는 근거 범위 안에 있다.

### 대사별 판정
| 대사 | F | 판정 |
|---|---|---|
| hook "바나나는 왜 휘어 있을까요?" | - | PASS |
| basics_0·1 줄기 위, 뿌리 아래 | F5 | PASS |
| twist_0 "송이는 거꾸로 매달려" | F1 | PASS (Morton "upside down") |
| twist_1 질문 | F4 | PASS |
| explain_0 "줄기 끝에서 나온 뒤 아래로 굽어요" | F1 | PASS. Morton은 "generally"이고 서 있는 종류도 있다고 쓴다. 범위는 answer_1의 품종 단서와 answer_0의 "흔히 먹는"으로 좁혀진다. 원인(무게)을 말하지 않아 과장도 없다 |
| explain_1 "덮개 잎이 들리면 작은 바나나들이 드러나요" | F2 | PASS. 포엽이 들린다(OGTR "reflexed", Morton "bract will lift"). 색 언급 없음 |
| explain_2 "중력 반대쪽, 위로 자라는 성질" | F4 | PASS (OGTR, S2) |
| explain_3 "송이는 아래로 매달려도 끝은 위로" | F4 | PASS |
| explain_4 "누운 줄기가 다시 위로 고개를 드는 것처럼요" | F5·F6 | PASS. 아래 (3) 참고 |
| answer_0 "우리가 흔히 먹는 바나나는 중력 반대쪽으로 자라서 휘어요" | F4·F7 | PASS (OGTR이 재배 바나나 기준으로 뒷받침) |
| answer_1 "품종마다 휘는 모양은 조금씩 달라요" | F7 | PASS (Genesys 5단계) |
| knowledge "바나나 열매는 중력 반대쪽, 위로 자라서 끝이 휜다" | F4 | WARN. "흔히 먹는"이라는 범위 한정이 빠졌다. 바로 앞 answer_1에서 품종 차이를 말하므로 FAIL은 아니다 |

### 중점 확인
- **(2) 금지 표현**: 대사·라벨 15종(scenes.json `text` 전수)과 knowledge에 빛·햇빛·굴광성, 열대우림, 씨, 적응("살아남으려고"), 옥신·호르몬, 포엽 색(보라), 학년·학기가 없다. PASS. 화면에도 해, 옥신 입자, 씨, 벌·꽃가루가 없다(스틸 6장과 추가 추출 프레임 11장 확인. art.py 주석에도 금지 목록이 명시됨). 덮개 잎은 G/e 녹색으로 그렸다.
- **(3) 비유**: "~처럼요"는 직유다. 무엇이 같은지는 "위로 고개를 든다"는 결과뿐이고 이유(옥신)는 말하지 않는다. 바나나도 줄기와 같은 메커니즘이라는 단정으로 읽히지 않는다. 다만 화면의 "=" 기호는 대사보다 강하다(4번 WARN 참고). "중력 반대로 위로 휜다"는 결과는 두 쪽 모두 근거가 있어서(OGTR, F5) 사실 오류는 아니다.
- **(4) 송이 구조 연출**: 프레임 600·660에서 헛줄기 꼭대기로 나온 꽃대가 아래로 굽는다(OGTR "emerges upwards ... before bending down"). 740·780에서 녹색 덮개 잎 한 장이 들리며 작은 열매가 드러난다. 950→1030(grow_1→4)에서 꽃대는 아래로 고정되고 열매 끝이 아래→옆→위로 돈다. OGTR "turn upwards as they develop"과 맞는다. 꽃대 끝에는 수꽃 쪽 봉오리(bell)가 남아 있어 암꽃 밑동·수꽃 끝 배치(F2)와도 맞는다. PASS.
  - 참고: 성장하면서 색이 G→Y→y로 바뀐다. 실제로는 대개 초록일 때 수확하지만, 대사가 익는 과정을 말하지 않으므로 허용한다.

## 2. 자막 — PASS
- subtitles.srt 13개 큐가 script.json 텍스트와 줄바꿈까지 완전히 같다(스크립트로 비교).
- 모든 대사가 2줄 이내다. 한 줄 최대 17자(answer_0 둘째 줄)지만 스틸에서 상자 안에 잘림 없이 들어간다.
- 강조 단어는 대사당 1개이고 모두 본문에 있다. 오탈자·띄어쓰기 문제 없음.

## 3. 음성 — PASS (텍스트 기준) / 청취 검수 필요
- voice.json `say` 13개가 자막 텍스트(줄바꿈만 공백으로)와 같다. 숫자가 없어 한글 풀이 문제도 없다.
- 실제 발음·억양(예: "덮개 잎" 연음, "휘어")은 들을 수 없어 **미확인**이다. 사람의 청취 검수가 필요하다.

## 4. 그래픽 — PASS (WARN 2)
- assets 34개 전부 PAL 밖의 색이 0개, 반투명 픽셀이 0개다(스크립트로 확인). 블러·그라데이션 없음.
- 브랜드 고정 요소: 로고, EXP 바, "누리" 이름표 자막 상자, ▼ 표시가 모든 장면에 있다. 엔딩에 ★, KNOWLEDGE +1, 지식 카드, 환호하는 누리, "오늘도 교과서 너머로!"가 있다. 누리 원본 변형 없음. PASS.
- WARN(twist): 확대 창 테두리 왼쪽 위가 "교과서 너머" 로고 상자와 몇 px 겹치고, 누리가 확대 창 오른쪽 테두리에 걸친다. 가독성에는 문제가 없다.
- WARN(explain⑤): 누운 줄기와 바나나 사이의 "=" 기호가 "같은 원리"로 읽힐 수 있다. 대사는 "처럼요"다.
- 참고: explain·answer 장면 일부 프레임에서 하늘 구름 스프라이트가 꽃대 위쪽 끝에 닿아 보인다. 사소함.

## 5. 기술 — PASS
`python tools/qa.py banana-curve`를 직접 실행했고 결과는 TECH QA: PASS다. mp4, H.264/AAC, 1080×1920, 30fps, 52.31초, yuv420p, -16.65 LUFS, true peak -6.05 dBTP, 나레이션 싱크 최대 지연 0ms(13줄), 프레임 수 1569 = timeline, 나레이션 겹침 없음, 고정 엔딩 대사, SRT 13큐, 에셋 모두 존재.

## 6. 라이선스 — WARN
- 폰트: Pretendard ExtraBold, Galmuri11 Bold 모두 SIL OFL 1.1(STYLE_GUIDE 기준). PASS. 폰트 파일에 포함된 라이선스 문구는 직접 열어 보지 않았다.
- BGM·효과음: `tools/chiptune.py` 자체 합성(blip, whoosh, ding, powerup). PASS.
- TTS: edge-tts `ko-KR-SunHiNeural`은 상업적 이용 조건이 명확하지 않다. **WARN**: 수익화 전에 상업 라이선스 TTS로 교체해야 한다.

## 수정 요청
필수 수정은 없다. 아래는 권고다.
1. **researcher**: research.md 출처표에 OGTR *The Biology of Musa L. (banana)*(2008 v1, 이후 2016·2023 개정)를 S13으로 추가한다. F4 검증을 "교차검증(정부 문서 포함)"으로 올리고, F1의 "꽃대가 위로 나온 뒤 무게로 굽는다"와 F2의 "포엽이 하루 한 장씩 밑동에서 끝으로 열린다"도 S13으로 보강한다. 최신판 원문 대조는 아직 하지 못했다고 적는다.
2. **writer**(선택): knowledge를 "흔히 먹는 바나나 열매는 / 중력 반대쪽으로 자라 끝이 휜다"처럼 범위를 한정하는 쪽을 검토한다. 바꾸면 timeline부터 다시 만든다.
3. **animator**(선택): explain⑤의 "=" 라벨을 "처럼" 또는 "≈"로 바꾸는 것을 검토한다. twist 확대 창을 아래로 약 2 논리 px, 왼쪽으로 약 2 논리 px 옮겨 로고·누리와의 겹침을 없앤다.
4. **사람(청취)**: 업로드 전에 나레이션을 직접 들어 본다.

## 승인 사유
사실 대사는 모두 출처 원문 범위 안에 있다. 가장 약했던 F4는 OGTR 원문으로 보강 확인했다. 금지 표현·금지 그림이 없고, 기술 QA와 팔레트·브랜드 요소가 모두 통과했다. 남은 WARN은 표현 강도와 사소한 배치 문제, 그리고 채널 공통 TTS 라이선스 문제다.
업로드는 하지 않았다. 사용자가 승인한 뒤 사람이 직접 한다.
