VERDICT: APPROVED

# 검수: mars-blue-sunset (화성에서는 노을이 파란색이라고?)
검수일 2026-12-18 · 기준 brand/STYLE_GUIDE.md · FAIL 0 / WARN 5

## 1. 사실: PASS
대사 12개를 하나씩 research.md의 F번호와 대조했다.

| 대사 | F | 판정 |
|---|---|---|
| 화성에서는 노을이 파란색이라고? | F3 | PASS. 훅에 쓴 질문이고, 다음 대사들("해 주변이", "하늘 전체가 아니라")이 바로 바로잡는다 |
| 지구 노을은 붉어요. 파란빛이 흩어져 빠지거든요. | F1 | PASS. '단순화해도 되는 부분' 범위이고 '산란'이라는 용어를 쓰지 않았다 |
| 그런데 화성은 낮 하늘이 주황빛이에요. | F2 | PASS (S1 "orange or reddish") |
| 해 질 녘엔 오히려 해 주변이 푸르스름해져요. | F3 | PASS. 하늘 전체가 아니라 해 주변이라고 한정했다 |
| 하늘 전체가 아니라 해 가까이만 푸른빛이에요. | F3 | PASS. 오개념 '하늘 전체가 파랗다'를 직접 바로잡는다 |
| 열쇠는 화성 공기 속 아주 고운 먼지예요. | F4 | PASS |
| 먼지 크기가 알맞아서 파란빛이 조금 더 잘 뚫고 와요. | F4 | PASS. S6 "right size ... slightly more efficiently"와 거의 같은 말이다 |
| 흩어진 파란빛은 해 쪽 가까이에 머물러요. | F4 | PASS (S6 "stays closer to the direction of the sun") |
| 노랑·빨강 빛은 하늘에 더 넓게 퍼지고요. | F4 | PASS. 피할 표현인 "붉은빛은 안 흩어진다"를 쓰지 않았다 |
| 해 질 녘엔 햇빛이 먼지 속을 길게 지나 푸른빛이 뚜렷해져요. | F5 | PASS (S7 "longer path in the atmosphere", S8 "only becomes apparent near sunrise and sunset") |
| 화성에 서 있다면 맨눈으로도 보일 거래요. | F8 | PASS. 전해 들은 말투("~거래요")로 단정을 피했다 |
| 오늘도 교과서 너머로! | 고정 문구 | PASS |

피할 표현도 하나씩 확인했다. "온통 파랗다", "파란빛만 흩뜨린다", "반사해서", "완전히 밝혀졌다", "큐리오시티가 처음", "사진이 눈과 똑같다", 먼지 크기 비교나 수치, 2022 개정 단원명은 모두 나오지 않는다. knowledge 문장도 F3·F4와 맞는다.

**출처 원문을 직접 열어 다시 확인한 것 (3개)**
- S1 spaceplace.nasa.gov/blue-sky: "Even more of the blue light is scattered, allowing the reds and yellows to pass straight through", "During the daytime, the Martian sky takes on an orange or reddish color.", "as the Sun sets, the sky around the Sun begins to take on a blue-gray tone." → F1, F2, F3 일치
- S7 JPL PIA19400: sol 956(2015-04-15), 게일 크레이터, "first sunset observed in color", 고운 먼지 때문에 파란빛이 "penetrate"하고 "stay closer to sun's part of the sky", 노랑·빨강은 "wider scattering", "most pronounced near sunset ... longer path" → F4, F5, F6 일치
- S5 NASA Science(Mars sunrise/sunset): "Martian sunsets would appear bluish to human observers", "the bluish glow in the sky above the Sun would be visible to us if we were there" → F8 일치

## 2. 자막: PASS (WARN 1)
- subtitles.srt의 12개 큐가 script.json의 text와 줄바꿈까지 같다. 오탈자는 없고, 띄어쓰기("해 질 녘엔", "해 쪽 가까이에", "맨눈으로도")도 맞다. 모든 대사가 2줄 이하다.
- 강조 단어는 대사마다 1개이고 노랑(y)만 쓴다. 강조한 말이 각 대사의 핵심어와 맞는다.
- **WARN**: 한 줄이 가이드의 "약 15자"를 넘는 줄이 있다. "파란빛이 조금 더 잘 뚫고 와요."(18자), "길게 지나 푸른빛이 뚜렷해져요."(17자), "해 질 녘엔 햇빛이 먼지 속을"(16자)이다. 렌더 프레임(28초, 41초)에서는 자막 상자 안에 들어가고 잘리지 않아서 승인에는 지장이 없다.

## 3. 음성: PASS (청취 검수 필요)
- voice.json의 say 12개가 자막과 같은 뜻이다. 다른 점은 "노랑·빨강"을 "노랑, 빨강"으로 쉼표 처리한 것뿐이다. 풀어 써야 할 숫자는 없다.
- 엔진 edge-tts ko-KR-SunHiNeural, 속도 +12%로 채널 고정값과 같다.
- 실제 발음은 듣지 못했다. 사람이 들어서 확인해야 하는 부분: "녘엔", "푸르스름해져요", "뚫고"가 자연스럽게 들리는지.

## 4. 그래픽: PASS (WARN 2)
qa/*.png 6장을 봤고, 렌더에서 12, 20, 24, 28, 32, 37.8, 41, 43.2초 프레임을 더 뽑아 직접 봤다.
- 브랜드 고정 요소인 누리, 이름표가 붙은 자막 상자, 좌상단 로고, EXP 바(차례로 차오름), 엔딩의 ★ KNOWLEDGE +1과 획득한 지식 카드, "오늘도 교과서 너머로!"가 모두 있다.
- 과학적으로 맞게 그렸다. 화성 노을 장면은 해 주변 후광만 푸르고 하늘은 노랑~주황이다. "여기만 푸르스름" 도식도 바깥 호는 주황, 안쪽만 파랑이라 F3에 맞다. 좁게/넓게 퍼지는 도식과 한낮/노을 빛 경로 비교가 F4, F5와 맞는다.
- 텍스트끼리 겹치지 않고, 잘린 곳 없이 읽힌다. 픽셀은 선명하다.
- **WARN (animator)**: qa/explain.png 스틸이 "넓게 퍼짐" 라벨이 뜨기 전(line 4, off 2.0~2.3) 프레임이라서 라벨이 안 보인다. 렌더 37.8초에는 라벨이 정상으로 나온다. 영상 문제가 아니라 QA 스틸을 찍는 시점 문제다.
- **WARN (pixel-artist)**: answer 장면의 한낮/노을 두 패널이 바깥 어두운 프레임 테두리보다 좌우로 몇 px 넘친다(41초, 43.2초). 눈에 띄는 정도는 작다.

## 5. 기술: PASS
`python tools/qa.py mars-blue-sunset`를 직접 실행했고 결과는 TECH QA: PASS다.
mp4, H.264/AAC, 1080×1920, 30fps, 51.35초, yuv420p, -17.05 LUFS, true peak -5.68 dBTP, 나레이션 싱크 최악 지연 0ms(12줄), 프레임 수 1540 = 타임라인 1540, 나레이션 겹침 없음, 고정 엔딩, SRT 12큐 = 12줄, 에셋 전부 있음.

## 6. 라이선스: PASS (WARN 2)
- 폰트: Pretendard, Galmuri11. 스타일 가이드에 따르면 둘 다 SIL OFL 1.1이고 영상에 넣어도 된다. **WARN**: public/brand/fonts/에 OFL 라이선스 텍스트 파일이 없다. 영상에 넣는 것은 문제없지만, 폰트 파일을 재배포한다면 함께 넣어야 한다.
- BGM과 효과음: tools/chiptune.py로 직접 합성한 음원(blip 등)이다. 외부 샘플은 쓰지 않는다.
- **WARN (채널 공통)**: edge-tts는 상업적 이용 조건이 명확하지 않다. 수익화 전에 상업 라이선스가 있는 TTS로 바꿔야 한다(STYLE_GUIDE 64-65행).

## 승인 사유와 남은 WARN
FAIL이 없다. 남은 WARN은 다음 5개이고, 모두 사실 정확도와 시청 품질에 영향을 주지 않거나 채널 공통 사항이어서 승인한다.
1. 자막 한 줄이 15자를 넘는 줄 3개 (writer: 다음 에피소드부터 15자 안팎으로 줄 나누기)
2. qa/explain.png 스틸 시점 (animator: 스틸을 장면 마지막 라벨이 뜬 뒤에 찍기)
3. answer 패널이 프레임 테두리를 약간 넘침 (pixel-artist: path_noon/path_dusk 패널 폭이나 x를 몇 px 줄이기, 선택 사항)
4. 폰트 폴더에 OFL 라이선스 파일이 없음 (채널 공통)
5. edge-tts 상업 이용 조건 (채널 공통, 수익화 전에 교체)

미확인: 실제 음성 청취, BGM 덕킹을 귀로 들어 보는 확인.
업로드는 하지 않았다. 사용자가 승인한 뒤 사람이 직접 한다.
