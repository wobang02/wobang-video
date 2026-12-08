VERDICT: APPROVED

# 검수: antarctic-fish-antifreeze (남극의 물고기가 얼지 않는 이유는?)
검수일: 2026-12-08 / 영상: `renders/antarctic-fish-antifreeze.mp4` (53.01초, 1590프레임)
FAIL은 없고 WARN이 5건 있다. 모두 사실 오류나 브랜드 위반이 아니어서 승인한다. 사유는 항목별로 적었다.

## 요약
| 항목 | 판정 |
|---|---|
| 1. 사실 | PASS (WARN 2: twist_0 "남극 바다" 범위, explain_1 "노토테니아류" 용어 설명 없음) |
| 2. 자막 | PASS |
| 3. 음성 | PASS (텍스트 기준) / 청취 검수 필요 |
| 4. 그래픽 | PASS (WARN 1: explain 온도계·확대 원이 얼음판 위에 겹침) |
| 5. 기술 | PASS (WARN 1: 장면별 목표 구간 차이 5건) |
| 6. 라이선스 | WARN (edge-tts 상업 이용 조건 불명확) |

## 1. 사실: PASS
### 원문 재확인 (직접 열람)
| 출처 | 확인한 원문 | 대사 |
|---|---|---|
| S1 PNAS 2014 (PMC4209995) | "freezing seawater (−1.9 °C)", 체액 평형 어는점 "approximately −0.7 to −1.0 °C", 혈청 평균 "−1.04 °C", 단백질이 "irreversibly bind to ice crystals that enter the body", 비장의 얼음 "The presence of ice in the deep-seated spleen" | basics_1, twist_1, explain_2·3·4, answer_1 |
| S2 Cheng & Detrich 2007 (NCBI eutils로 초록 확인) | "the gain of novel antifreeze proteins, which are obligatory for survival in icy seawater, by most notothenioids" | explain_1 |
| S4 OpenLearn 5.2 | "while seawater freezes at −1.9° C, fish blood would be expected to freeze at −1 to −0.6° C", "bind to ice-crystals and prevent them from growing larger than tiny nuclei", "almost all antarctic fish have some kind of antifreeze" | basics_1, twist_1, explain_3 |
| S5 PBS (영상 대본) | "freezing point of seawater is -1.9 degrees Celsius", "fish are only about one-half as salty as the sea", "to as low as -2.7", "eventually end up in its spleen" | twist_1, explain_4 |
| S3 Univ. of Oregon 2014 | "binding to ice crystals that enter their bodies and preventing them from growing", "some ice remained inside their bodies" | explain_2·3, answer_1 |
| S9 와글와글문서마당 | "[4과02-02] 다양한 환경에 서식하는 동물을 조사하여 동물의 생김새와 생활 방식이 환경과 관련되어 있음을 설명할 수 있다." / 해설 "적응 개념은 다루지 않는다." | 교과 연결 |

- S2 본문(PMC 페이지, Europe PMC, Royal Society)은 봇 차단과 500/403 오류로 열지 못했다. 그래서 F7(77%, 90%)과 F6의 파타고니아이빨고기 문장, -1.91℃는 **미확인**이다. 셋 다 대본에 쓰이지 않았으므로 판정에는 영향이 없다.

### 대사별 판정
| 대사 | F | 판정 |
|---|---|---|
| hook "얼음 바다 속 물고기는 왜 얼지 않을까요?" | F1 | PASS |
| basics_0 "물은 0℃에서 얼지만," | F1 | PASS |
| basics_1 "바닷물은 소금 때문에 약 -1.9℃에서 얼어요." | F1 | PASS (S1·S4·S5. '약'이 붙어 있음) |
| twist_0 "남극 바다는 일 년 내내 그 온도 근처예요." | F1 | **WARN**. 출처의 '연중 결빙 수온'(S2 "perennial", S1 "polar oceans")은 남극 대륙 가까운 바다 이야기다. 남극해 북쪽은 더 따뜻하다. "근처"와 hook의 "얼음 바다"가 범위를 좁혀 주므로 FAIL은 아니다 |
| twist_1 "물고기 피는 덜 짜서 약 -1℃면 얼어야 해요." | F2 | PASS (S1 −1.04℃, S4 −1~−0.6℃, S5 절반 염분) |
| explain_0 "비밀은 피 속에 있는 특별한 단백질" | F3 | PASS |
| explain_1 "노토테니아류 물고기 대부분이 갖고 있죠." | F3·F6 | PASS (S2 "most notothenioids"와 일치. 화면에도 물음표 붙은 물고기 한 마리를 두어 '전부'로 보이지 않는다). 다만 **WARN**: '노토테니아류'가 남극 물고기의 주된 무리라는 설명이 대사에도 화면에도 없다 |
| explain_2 "작은 얼음 알갱이는 몸속에 들어오기도 해요." | F4·F9 | PASS ("전혀 안 생긴다" 오류를 피함) |
| explain_3 "단백질이 얼음에 붙어 더 자라지 못하게 막아요." | F4 | PASS (모든 출처 공통) |
| explain_4 "몸속이 어는 온도가 바닷물보다 낮아져요." | F5 | PASS. 숫자 -2.7℃를 쓰지 않았다(대사, 라벨, art.py, scenes.json 모두 grep으로 확인). S1의 "lower the temperature at which ice grows"도 같은 뜻이어서 정성적 표현은 출처 두 곳이 뒷받침한다 |
| answer_0·1 | F3·F4·F9 | PASS |
| knowledge "피 속 단백질이 얼음에 붙어 / 얼음이 자라지 못하게 막는다" | F4 | PASS |

### 중점 확인
- '대부분 노토테니아류' 범위: 대사와 라벨("노토테니아류 대부분")에 들어 있다. "모든 남극 물고기"라는 표현은 없다. PASS
- 바닷물 약 -1.9℃, 피 약 -1℃: 둘 다 '약'이 붙었고 원문과 일치한다. PASS
- 단백질이 얼음 결정에 붙어 성장을 막는다: S1·S3·S4 원문과 일치한다. PASS
- 몸속 작은 얼음의 존재: explain_2와 answer_1에 나온다. S1(비장)과 S3 원문과 일치한다. PASS
- -2.7℃ 미표기: 대본, 화면 라벨 15종, voice.json 어디에도 없다. PASS
- '적응' 미사용: script.json, scenes.json, voice.json, 화면 라벨에 '적응'이 없다. 교과 연결 [4과02-02]의 성취기준과 해설은 원문으로 재확인했다. 업로드 문구를 쓸 때도 "적응"을 성취기준 문구처럼 쓰지 말아야 한다. PASS
- 금지 연출: 흰 피, 따뜻한 물고기(열기·김)가 없다. 스틸 6장과 추출 프레임 6장(10.5, 19.8, 27.5, 31.0, 35.5, 39.8초)으로 확인했다. PASS

## 2. 자막: PASS
- subtitles.srt의 13개 큐가 script.json 텍스트와 줄바꿈까지 같다. 스크립트로 비교했다.
- 모두 2줄 이내다. 한 줄은 최대 15자이고, 스틸에서 상자 안에 잘림 없이 들어간다.
- 강조 단어는 모두 본문에 있다. explain_3은 강조가 2개("붙어", "자라지 못하게")지만 핵심 원리라 적절하다. 오탈자나 띄어쓰기 문제는 없다.

## 3. 음성: PASS (텍스트 기준) / 청취 검수 필요
- voice.json의 `say` 13개가 자막과 같은 뜻이다. 숫자는 한글로 풀었다("영 도", "영하 일 점 구 도", "영하 일 도"). `say`에 아라비아 숫자는 0개다.
- 엔진은 edge-tts `ko-KR-SunHiNeural` +12%이고 브랜드 고정값과 같다.
- 실제 발음은 들을 수 없어 **미확인**이다. 특히 "노토테니아류", "영하 일 점 구 도"는 사람이 들어 봐야 한다.

## 4. 그래픽: PASS (WARN 1)
- 브랜드 고정 요소: 모든 장면에 로고, EXP 바, "누리" 이름표 자막 상자, ▼가 있다. 엔딩에 ★, KNOWLEDGE +1, 지식 카드, 환호하는 누리, "오늘도 교과서 너머로!"가 있다. PASS
- 픽셀 선명도: 블러나 안티앨리어싱이 보이지 않는다. 에셋 30개 중 팔레트 밖 색은 배경 2장(bg_lab, bg_sea)에만 있다. `vgradient` 밴드형 그라데이션 단계색이고 다른 에피소드 배경과 같은 방식이다. 반투명 픽셀은 bg_sea의 반짝임(알파 120)과 lens 유리(알파 170)에 일부러 넣었다. 부드러운 그림자나 블러는 아니라서 허용한다.
- 장면별 정보 전달
  - basics: "0℃"와 "약 -1.9℃" 라벨이 두 비커 위에 정확히 나온다.
  - twist: 바다·피 온도계와 "피: 약 -1℃에서 얼어야 함" 띠가 대사와 맞는다.
  - explain②: 체크 4마리와 물음표 1마리로 '대부분'을 보여 준다.
  - explain④: 얼음 결정에 단백질이 붙고 "성장 STOP"이 나온다.
  - explain⑤: "더 낮다"로 보여 주고 숫자는 없다.
- **WARN(explain)**: 온도계 두 개(39.8초)와 피 확대 원(31~36초)이 배경의 얼음판과 누리 아래 얼음판 위에 겹쳐 그려진다. 가독성 문제는 없고 레이어 순서도 자연스럽지만 얼음판이 잘려 보인다.

## 5. 기술: PASS (WARN 1)
`python tools/qa.py antarctic-fish-antifreeze`를 직접 실행했고 결과는 TECH QA: PASS(15/15)다.
- 컨테이너 mp4, H.264/AAC, 1080×1920, 30fps, 53.01초(허용 45~55초), yuv420p
- 음량 -16.16 LUFS, true peak -6.32 dBTP
- 나레이션 싱크 최대 지연 0ms(13줄), 프레임 수 1590 = timeline, 나레이션 겹침 없음, 고정 엔딩 대사, SRT 13큐, 에셋 모두 존재
- **WARN**: 장면별 목표 구간(hook 0-3, basics 3-10, twist 10-18, explain 18-38, answer 38-46, ending 46-50초)과의 차이가 1.5초를 넘는 경고가 5건 있다. 실제 구간은 hook 0-4.0, basics 4.0-11.5, twist 11.5-20.5, explain 20.5-40.5초이고 전체 53.0초는 허용 범위 안이다. 대사 길이에 맞춰 뒤로 밀린 것뿐이라 승인을 막을 사유는 아니다.
- 검수 과정 기록: WARN 문구를 확인하려고 `tools/timeline.py`를 같은 입력으로 다시 실행했다. timeline.json과 subtitles.srt가 다시 쓰였지만 내용은 같다(1590프레임, 큐 시각 동일, 재생성 후 SRT 재확인). 렌더 파일은 건드리지 않았다.

## 6. 라이선스: WARN
- 폰트: Pretendard ExtraBold, Galmuri11 Bold는 SIL OFL 1.1이다(STYLE_GUIDE 기준). PASS. 폰트 파일의 라이선스 문구는 직접 열어 보지 않았다.
- BGM·효과음: brand/audio의 blip, ding, whoosh는 `tools/chiptune.py`로 자체 합성했다. PASS
- TTS: edge-tts는 상업적 이용 조건이 명확하지 않다. **WARN**. 수익화 전에 상업 라이선스 TTS로 바꿔야 한다(STYLE_GUIDE에도 같은 주의가 있다).

## 수정 요청
필수 수정은 없다. 아래는 권고다.
1. **writer**(선택): twist_0을 "남극 대륙 가까운 바다는 일 년 내내 그 온도 근처예요."처럼 범위를 좁히는 것을 검토한다. explain_1은 "남극 물고기 중 노토테니아류 대부분이" 또는 "남극빙어 같은 노토테니아류 대부분이"처럼 이 무리가 무엇인지 알려 주는 쪽을 검토한다. 대사를 바꾸면 tts부터 다시 만들고 전체 길이가 55초를 넘지 않는지 확인한다.
2. **researcher**: F1 문장 "남극 바닷물은 늘 약 -1.9℃ 안팎"을 "남극 대륙 가까운 바다(고위도 대륙붕)는"으로 범위를 적는다. S2 본문은 봇 차단으로 이번 검수에서 재확인하지 못했으므로 F6·F7의 원문 인용을 다음에 다시 확인할 수 있게 접근 경로를 적어 둔다.
3. **animator**(선택): explain 장면에서 온도계와 확대 원이 얼음판에 겹치지 않도록 얼음판을 숨기거나 위치를 조정한다.
4. **copywriter**(다음 단계 주의): 교과 연결은 "초등 3~4학년 과학 '동물의 생활'(2022 개정)과 연결"까지만 쓴다. '적응'이라는 말과 -2.7℃ 수치는 쓰지 않는다.
5. **사람(청취)**: 업로드 전에 나레이션을 직접 들어 본다. 특히 "노토테니아류"와 숫자 읽기를 확인한다.
