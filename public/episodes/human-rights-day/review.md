VERDICT: APPROVED

# 검수: human-rights-day (인권의 날은 왜 12월 10일일까?)
검수일 2026-12-02 · 검수 reviewer · 대상 `renders/human-rights-day.mp4` (52.59초)

FAIL 없음. WARN 6건이 있지만 사실 오류나 규격 위반은 아니어서 승인한다. 사유는 항목별로 적었다. 업로드는 하지 않았다.

## 1. 사실: PASS
출처 4개를 직접 열어 원문을 다시 확인했다(2026-12-02).
- S2 legal.un.org: "adopted by a vote of 48 to none, with 8 abstentions", "Paris, 10 December 1948", 결의 217 (III). Drafting Committee 사진 설명 "Mrs. Eleanor Roosevelt (USA), Chairman", 첫 회의 1947년 6월 9일. 이 페이지에는 2차 대전 언급이 없다.
- S4 research.un.org/udhr75: "Adopted by General Assembly resolution 217 A (III) on 10 December 1948", "Its 30 articles", "most translated document in the world, available in more than 500 languages", "The occurrence of the Second World War displaced millions of people."
- S5 Amnesty: 2차 대전 중 "barbarous acts … outraged the conscience of mankind"에 대한 반응으로 1948년 채택, "Chair of Human Rights Commission", 30개 조항, "most translated document in the world".
- S7 FRUS 1950: 인권의 날 결의는 미국이 제안했고 제3위원회에서 44–0–4로 가결됐다. "observe December 10 of each year as Human Rights Day". 총회 채택은 12월 4일(각주 9). 결의 번호 423(V)는 각주 순서로 보아 맞을 가능성이 높지만 원문에 명시되어 있지는 않다. 대본에 번호를 쓰지 않았으므로 문제없다.

| 대사 | F | 판정 |
|---|---|---|
| 왜 12월 10일이 인권의 날일까요? | - | PASS |
| 사회 시간에 배운 인권, 누구나 누리는 권리예요. | 교과 연결 | PASS. 단원명과 코드를 쓰지 않았다 |
| 그런데 여러 나라가 함께 만든 인권 약속이 있어요. | F1 | PASS. 아래 WARN-1 참고 |
| 그 약속과 12월 10일은 무슨 관계일까요? | F1 | PASS |
| 제2차 세계대전 때 끔찍한 일이 많이 벌어졌어요. | F4 | PASS. 2차 대전만 언급하고 "두 차례 대전"이라는 표현은 쓰지 않았다 |
| 그 반성으로 여러 나라 대표가 함께 선언을 썼어요. | F4, F5 | PASS. 공동 작업으로 서술했다 |
| 의장은 미국의 엘리너 루스벨트였어요. | F5 | PASS. 인권위원회와 초안위원회 모두 의장이 루스벨트였다. "영부인"이라는 표현은 쓰지 않았다 |
| 1948년 12월 10일 유엔 총회에서 채택됐어요. | F1 | PASS. "만장일치"를 쓰지 않았다. 화면 라벨 "1948.12.10 파리·유엔 총회"도 맞다 |
| 30개 조항으로 된 세계인권선언이에요. | F3 | PASS. 화면 라벨 "전문 + 30개 조항"도 맞다 |
| 1950년 유엔은 이날을 인권의 날로 기념하자고 했어요. | F6 | PASS. 1948년과 1950년을 구분했고 "권고"로 서술했다. 라벨 "1950년 유엔 권고"도 맞다 |
| 이 선언은 세계에서 가장 많이 번역된 문서예요. | F7 | PASS. 언어 수를 쓰지 않아 출처 간 숫자 차이 문제를 피했다 |
| 획득한 지식: 12월 10일은 세계인권선언이 채택된 날이라 인권의 날이다 | F1, F6 | PASS |

- WARN-1: "인권 약속"은 법적 구속력이 있는 조약으로 오해될 여지가 약간 있다. 다만 explain 장면에서 곧바로 "선언"이라고 바로잡고, 법적 구속력이나 처벌을 언급하지 않으므로 허용 범위로 본다. 영상 설명에 "선언"이라고 명시했다.

## 2. 자막: PASS
- `subtitles.srt`의 12개 큐는 script.json의 `text`와 글자, 줄바꿈까지 일치한다. 오탈자와 띄어쓰기 오류는 없다.
- 모든 대사가 2줄 이하다. 가장 긴 줄인 "인권의 날로 기념하자고 했어요."(16자)는 42초 프레임에서 상자 안에 들어오는 것을 확인했다.
- 강조는 대사당 1개, 노랑으로만 했고 핵심어가 맞다.

## 3. 음성: PASS (청취 검수 필요)
- voice.json의 `say` 12개는 자막과 뜻이 같다. 숫자는 한글로 풀어 썼다(십이월 십일, 제이차, 천구백사십팔 년, 서른 개, 천구백오십 년).
- 엔진 edge-tts, `ko-KR-SunHiNeural`, +12%로 채널 고정값이다.
- 실제 발음은 듣지 못했다. 청취 검수가 필요하며 특히 "엘리너 루스벨트", "천구백사십팔 년", "제이차"를 들어 봐야 한다.

## 4. 그래픽: PASS (WARN 4건)
확인한 이미지: `qa/*.png` 6장과 렌더에서 직접 뽑은 프레임 6장(12, 20.5, 28.5, 33, 42, 46.5초).
- 누리, 자막 상자와 "누리" 이름표, HUD, KNOWLEDGE +1 엔딩(★, 획득한 지식 카드, 환호하는 누리, "오늘도 교과서 너머로!")이 모두 정상이다.
- 자막 상자는 y 300~366 영역에 있고, 하단 플랫폼 UI 영역에는 중요한 요소가 없다.
- WARN-2: answer_1 구간(46.5초)에서 날아드는 언어 카드가 두루마리 제목 "세계인권선언"의 가운데("인권")를 잠깐 가린다. 움직이는 중에 일어나는 일이라 치명적이지는 않다.
- WARN-3: ending의 ★ 뒤에 회색 사각형과 빈 테두리 사각형이 남아 있다. answer 장면에서 두루마리 뒤로 보이는 달력 조각과 같은 잔여 소품으로 보인다. answer 장면 두루마리 상단 뒤에도 같은 조각이 보인다.
- WARN-4: explain_0의 연기는 반투명 원형 덩어리로 겹쳐 있어 "블러와 부드러운 효과 금지" 규칙에 다소 어긋나 보인다. 외곽은 픽셀 계단이 살아 있다.
- WARN-5: 밝은 배경(hook, basics, answer)에서 HUD의 "EXP" 노랑 글자의 대비가 약하다. 엔진 공통 문제라 이번 에피소드에서는 수정하지 않는다.
- 참고: twist 장면에서 누리가 살짝 기울어져 있다(엔진 모션). 스프라이트 자체는 바뀌지 않았다.

## 5. 기술: PASS
`python tools/qa.py human-rights-day`를 직접 실행했다. 15/15 PASS.
- 1080×1920, 30fps, 52.59초, H.264/yuv420p, AAC
- -16.77 LUFS, true peak -5.95 dBTP
- 나레이션 싱크 최대 지연 0ms(12줄), 프레임 수 1578 vs 1577, SRT 큐 12개
- WARN-6: 타임라인이 목표보다 늦어졌다. answer 39.4~48.5초(목표 38~46초), ending 48.6~52.6초(목표 46~50초). explain의 실측 나레이션이 길어서 뒤 장면이 밀렸다. 총 길이는 허용 범위(45~55초) 안이다.

## 6. 라이선스: PASS (WARN 1건, 채널 공통)
- 폰트: Pretendard와 Galmuri11은 SIL OFL 1.1이다(STYLE_GUIDE 기준). 영상에 넣어 쓰는 것은 허용된다. `public/brand/fonts/`에 라이선스 전문 파일은 없지만 폰트 파일을 재배포하지 않으므로 이번 건에는 영향이 없다.
- BGM과 효과음: `tools/chiptune.py`는 wave를 쓰기만 하고 외부 파일을 읽지 않는다. timeline의 효과음은 모두 `brand/audio/*.wav`(자체 합성)다. 따라서 PASS.
- TTS: edge-tts는 상업적 이용 조건이 명확하지 않다(STYLE_GUIDE 8절). 비수익 게시는 가능하지만 수익화 전에 상업 라이선스 TTS로 교체해야 한다. 채널 공통 WARN이다.

## 수정 요청 (선택, 다음 렌더 때 반영)
- pixel-artist / animator: answer_1의 언어 카드 궤적이 두루마리 제목 "세계인권선언" 영역(대략 y 120~135 논리 px)을 지나지 않게 한다. answer와 ending에서 두루마리와 ★ 뒤에 남는 달력 조각이 보이지 않게 정리한다.
- pixel-artist: explain_0의 연기를 불투명 밴드형 픽셀 연기로 바꾸는 것을 검토한다.
- writer / sound-director: 나레이션을 줄여 answer를 38초 근처에서 시작하게 할지 검토한다(선택).
- 사람: 청취 검수(고유명사와 숫자 발음). 수익화 전에는 TTS 교체.

## 미확인
- 실제 음성 청취
- S1, S3, S6, S8 원문(이번에는 다시 열지 않았다. research.md의 인용만 확인했다)
- 결의 423(V)의 번호 원문(대본에 쓰지 않았다)
