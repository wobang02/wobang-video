VERDICT: APPROVED

# 검수: snow-quiet (눈이 내리면 세상이 조용해지는 이유)
검수일 2026-12-10 · 검수 담당 reviewer · FAIL 0 / WARN 4

## 1. 사실: PASS
출처 원문을 직접 다시 열어 확인했다(WebFetch).
- S1 NSIDC: "most of the total volume of a snow layer is made up of air", 물:눈 비율 "0.04 (4 percent) and 0.10 (10 percent)", 폭신한 새 눈은 "sound waves are readily absorbed into the snow surface", 녹았다 다시 얼어 매끄럽고 단단해진 표면은 "help reflect sound waves". F1, F3, F5 확인.
- S2 ScienceDaily (Herrin): "a couple inches of snow is roughly around 0.6 or 60 percent absorbing on average", "Snow is porous, in some ways like a commercial sound absorbing foam". F2, F4 확인. 이 기사에는 반사 이야기가 없다(F5 근거로는 S1·S4·S9가 맞다).
- S4 FOX Weather: "Freshly fallen snow lands somewhere on the scale around 0.6", 녹았다 다시 얼면 "do a 180 from absorptive to reflective". F4, F5 확인.
- S5 UBC: "Newly-fallen snow is generally in the 30-300 kg/m3 range". F3 계산 근거 확인.
- S3 LPM: 접속 실패(Socket closed). 미확인. F7은 research.md의 S3 인용에만 기대고 있다. 다만 F1·F2가 독립 출처로 확인되므로 "눈 자체가 흡수한다"는 결론은 성립하고, 대사도 "~것만은 아니에요"로 약하게 말해 문제가 없다.

대사별 확인:
| 대사 | F | 판정 |
|---|---|---|
| 눈 오는 날은 왜 조용할까요? | F1 | PASS (질문) |
| 소리는 벽에 부딪히면 반사돼요. | 없음 (교과 [4과08-03]) | PASS |
| 그런데 눈이 쌓이면 세상이 조용해지죠. | F1 | PASS |
| 사람이 밖에 덜 나와서 그런 것만은 아니에요. | F7 | PASS ("만은"으로 사람 요인을 부정하지 않음) |
| 갓 내린 눈은 얼음 알갱이 사이사이가 공기 틈이에요. | F2 | PASS |
| 그래서 쌓인 눈은 부피 대부분이 공기예요. | F3 | PASS (S1 원문 그대로. "90%" 같은 숫자를 쓰지 않음) |
| 소리가 이 틈에 들어가면 흡음 스펀지처럼 흡수돼요. | F1, F2 | PASS (S2의 "foam" 비유) |
| 갓 내린 폭신한 눈은 소리를 평균 절반 넘게 흡수해요. | F4 | PASS ("갓 내린", "평균", "절반 넘게"로 조건과 근사를 지켰다. 100% 흡수라고 하지 않음) |
| 눈 속 공기 틈이 소리를 빨아들인 거예요. | F1, F2 | PASS |
| 단, 녹았다 다시 언 눈은 소리를 반사해요. | F5 | PASS ("항상 흡수"라는 오개념을 피함) |

화면 텍스트:
- "흰 칸 = 얼음 / 파란 칸 = 공기": 격자 64칸 중 흰 칸 7개(약 11%). 앞 장면 돋보기의 색 체계(흰 알갱이 = 얼음, 파란 배경 = 공기)와 같고, S1의 물 4~10%와도 대략 맞는다. 숫자를 적지 않은 그림이라 PASS.
- 게이지 10칸 중 6칸, 라벨 "절반 넘게!": 평균 0.6과 일치. PASS.
- "단단한 눈 = 반사": S1(smooth and hard)과 research.md S3 인용("If snow becomes smooth and hard...")에 맞고, 대사 "녹았다 다시 언 눈"과도 어긋나지 않는다. PASS.
- "공기 틈", "대부분 공기", "눈 속 틈", "흡음 스펀지", "흡수", "공기 틈이 소리를 흡수", "소리의 반사": 모두 대사와 맞다.
- 엔딩 지식 문구 "갓 내린 눈의 공기 틈이 소리를 흡수해 조용해진다": "갓 내린" 조건이 있어 PASS.

## 2. 자막: PASS
- subtitles.srt 11개 큐의 텍스트와 줄바꿈이 script.json과 글자 하나까지 같다.
- 모두 2줄 이하이고, 오탈자나 띄어쓰기 오류는 없다.
- 강조 단어(조용할까요, 반사, 것만은 아니에요, 공기 틈, 대부분이 공기, 흡음 스펀지/흡수, 절반 넘게, 빨아들인)가 핵심어라 적절하다. 스틸에서 노란색으로 제대로 표시되는 것을 확인했다.

## 3. 음성: PASS (청취 검수 필요)
- voice.json의 `say` 11개가 자막과 같은 문장이다(줄바꿈만 다름). 숫자가 없어 한글 풀어쓰기 문제도 없다.
- 실제 발음과 억양은 들어 보지 못했다. 청취 검수가 필요하다. 특히 "흡음"을 [흐븜]으로, "빨아들인"을 자연스럽게 읽는지 확인해야 한다.

## 4. 그래픽: PASS (WARN 2)
qa/*.png 6장과 렌더 영상에서 직접 뽑은 프레임(8, 20, 23.2, 24.5, 25.9, 26.25, 28.5, 36.5, 40, 43.2, 44.5, 45.2, 45.7초)을 확인했다.
- 누리, 로고, EXP 바, 자막 상자(이름표 "누리"), KNOWLEDGE +1 엔딩, "오늘도 교과서 너머로!" 모두 정상이다. 픽셀도 선명하고, 자막 상자와 겹치거나 잘린 곳은 없다.
- WARN-G1: "대부분 공기" 라벨이 explain 1번 줄 끝 기준 off 3.37초에 나온다. 그런데 이 줄의 음성 길이는 3.312초라서, 라벨은 줄이 끝난 뒤 다음 줄("소리가 이 틈에...")이 시작될 때 약 0.3~0.5초만 깜빡이고 사라진다(26.25초 프레임에서 확인). 위치(y=66)도 격자 위쪽 흰 눈 띠와 겹쳐 대비가 약하다. 내용은 맞고 범례가 같은 정보를 전하므로 FAIL은 아니다.
- WARN-G2: answer 장면에서 반사되어 올라가는 경로선(color 'c', 145,266→210,196)이 하늘색 배경과 같은 색이라 거의 보이지 않는다(45.7초). 그리고 44.5초 프레임에서는 처음 나오는 wave_dim 스프라이트가 누리 모자와 얼굴에 짧게 겹친다. 반사파 스프라이트는 보이므로 "반사"라는 뜻은 전달된다.

## 5. 기술: PASS
`python tools/qa.py snow-quiet`를 직접 실행했고 TECH QA: PASS가 나왔다. 1080x1920, 30/1fps, 50.01s, H.264/AAC, yuv420p, -16.11 LUFS, true peak -6.21 dBTP, 싱크 최대 지연 0ms(11줄), 프레임 1500/1500, 큐 11개.

## 6. 라이선스: PASS (WARN 1)
- 폰트: STYLE_GUIDE에 따르면 두 글꼴 모두 SIL OFL 1.1이다. 폰트 파일의 라이선스 원문은 직접 열어 보지 않았다(STYLE_GUIDE 기재만 확인).
- BGM과 효과음: brand/audio(blip.wav 등)는 chiptune.py로 자체 합성한 것으로 기재되어 있다. 생성 과정은 다시 확인하지 않았다.
- WARN-L1: TTS는 edge-tts ko-KR-SunHiNeural이다. 상업적 이용 조건이 분명하지 않다(STYLE_GUIDE에도 같은 경고가 있다). 수익화 전에 상업 라이선스가 있는 TTS로 바꿔야 한다. 채널 전체에 해당하는 사항이다.

## 7. 기타 WARN
- WARN-F1: S3(LPM) 원문은 이번 검수에서 열지 못해 미확인이다. F7 근거로 S3만 있으므로, 가능하면 researcher가 다시 확인해 두면 좋다.

## 승인 사유
FAIL은 없다. WARN은 짧은 화면 연출 결함 2건, 출처 1곳 접속 실패, 채널 공통 TTS 라이선스 사항이다. 모두 사실 오류나 브랜드 위반이 아니다. 업로드는 사용자 승인 뒤 사람이 직접 한다.

## 수정 권장 (선택, 다음 렌더 때)
- animator: explain의 "대부분 공기" 라벨 키를 `line 1, off 2.0~2.5`로 앞당겨 1번 줄 음성 안에서 나오게 한다. 위치는 격자 아래 범례와 겹치지 않는 곳이나 격자 위 빈 공간(예: y=40 이하, 로고·EXP와 겹치지 않게)으로 옮긴다.
- animator: answer의 반사 경로선(object 25) 색을 하늘색 배경과 대비되는 'W'나 'y'로 바꾼다. 첫 wave_dim(object 26)의 시작 x를 누리 몸통 오른쪽(약 100 이상)으로 옮겨 모자와 겹치지 않게 한다.
- researcher: S3(lpm.org) 원문을 다시 열어 F7 인용("not just because there are fewer people outside")을 확인한다.
