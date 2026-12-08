VERDICT: APPROVED

# 검수: 나비는 발로 맛을 느낀다고? (butterfly-taste-feet)
- 검수 대상: renders/butterfly-taste-feet.mp4 (50.94s), research.md, script.json, subtitles.srt, audio/voice.json, scenes.json, timeline.json, art.py 헤더, qa/*.png
- 판정 요약: FAIL 0, WARN 5. 남은 WARN은 공개를 막을 정도가 아니어서 승인한다. 사유는 항목별로 적었다. 수정은 선택 사항이다.
- 검수 방법: `python tools/qa.py butterfly-taste-feet`를 직접 다시 돌렸다(15/15 PASS). 렌더에서 프레임 17장(1.5, 4.5, 9, 13, 17, 21, 25, 26, 29, 33, 37, 40.5, 41.5, 43.5, 45, 46.3, 49.5s)을 직접 뽑아 봤고, 다리 개수와 대롱 입은 원본 해상도 크롭으로 확인했다. qa/ 스틸 6장도 봤다. 출처 5개(S1, S3, S4, S8, S9)의 원문을 직접 열었다. S5(phys.org PDF)는 열었지만 본문 텍스트를 뽑지 못해 확인에 쓰지 않았다.

| 항목 | 결과 |
|---|---|
| 1. 사실 | PASS (+ WARN: '앞다리' 근거가 배추흰나비 쪽은 S9 하나) |
| 2. 자막 | PASS |
| 3. 음성 | PASS (청취 검수 필요) |
| 4. 그래픽 | PASS (+ WARN 2: 체크리스트 글꼴/외곽선, 감각털 반짝임 점이 작음) |
| 5. 기술 | PASS (+ WARN: basics 구간 길이) |
| 6. 라이선스 | WARN (TTS, OFL.txt 파일 없음. 채널 공통) |

## 1. 사실: PASS
### 원문을 직접 연 출처
- S1 칼턴대 생물학과: "Butterflies do indeed have contact chemoreceptors on their feet", 암컷의 관심은 "finding an appropriate plant for her offspring to feed on", 알을 낳기 전에 그 식물이 "safe (not toxic)"한지 확인한다. 입 쪽도 "can also taste with sensory organs on their mouth parts", 더듬이는 공기 중 분자(냄새). → F1, F3, F8과 일치.
- S4 Briscoe et al. 2013 (PLoS Genet): "female butterflies drum with their legs on the surface of leaves before laying eggs", *H. melpomene* "n∼80 sensilla/foretarsus for females; n = 0/foretarsus for males". → F2, F7과 일치. 단, 이 문장은 'forelegs'가 아니라 'legs'라고 쓴다(아래 WARN).
- S3 콜로라도대: 암컷이 알 낳을 식물을 찾을 때 "drum their feet violently on plant surfaces", 솔 모양 앞다리로 기주식물을 고르고, 가운데·뒷다리로 먹이를 맛본다는 것은 네발나비 무리 이야기다. → F2와 일치. research가 이를 네발나비 한정 '참고 사실'로 분리한 것도 맞다.
- S8 중국과학원: 배추흰나비 애벌레는 "cruciferous vegetables such as cabbage"를 좋아한다, 쓴맛 수용체가 sinigrin(글루코시놀레이트)에 맞춰져 있다, 글루코시놀레이트가 성충 발목마디 감각털을 자극하고 "feeding and oviposition responses"를 일으킨다, 쓴맛 수용체가 "female tarsi"에 많이 발현된다. → F4, F5와 일치.
- S9 Städler et al. 1995 (AGRIS 초록): "Ten different glucosinolates stimulated oviposition to varying degree when put on non-host plant leaves", 기록 부위는 암컷의 "prothoracic tarsi"(앞다리 발목마디), 같은 감각털 안에 설탕(sucrose)에 반응하는 세포가 있다. → explain_4("다른 잎에 바르면 거기에도 알을 낳았대요")와 F6(단맛) 근거를 원문으로 확인했다.

### 대사별 확인
| 대사 | F | 판정 |
|---|---|---|
| hook "나비는 발로 맛을 느낀다고?" | F1 | PASS. 사용자 지정 hook. 질문형이라 단정하지 않고, 본문에서 '다리 끝/발끝'으로 바로잡는다 |
| basics_0 "과학 시간에 배추흰나비 길러 봤죠?" | 교과 [4과04-01] | PASS. 2022 해설 원문이 관찰 동물 예로 배추흰나비를 든다(research S12 인용, 원문 미확인) |
| basics_1 "배추나 무 잎에 알을 낳고, 애벌레가 그 잎을 먹어요." | F5 | PASS. S8로 '배추 같은 십자화과' 확인. '무'는 S10(교과서 자료)에 기댐(원문 미확인) |
| twist_0 "그런데 애벌레는 아무 잎이나 먹지 못해요." | F3 | PASS. S1 |
| twist_1 "엄마 나비는 맞는 잎을 어떻게 알아볼까요?" | F3 | PASS |
| explain_0 "나비 다리 끝에는 맛을 느끼는 작은 털이 있어요." | F1 | PASS. '발바닥'이 아니라 '다리 끝'이라고 해서 research의 '발=발목마디' 주의를 지켰다 |
| explain_1 "암컷은 알을 낳기 전에 앞다리로 잎을 톡톡 두드려요." | F2 | PASS (+ WARN, 아래). '암컷'으로 한정했다 |
| explain_2 "그렇게 잎의 성분을 발끝으로 맛보는 거예요." | F2 | PASS |
| explain_3 "배추 같은 식물에는 쓴맛 성분이 들어 있는데요." | F4 | PASS. S8 'bitter receptor'. 나비가 '쓰다'고 느낀다고 말하지 않고 성분 이름으로만 썼다 |
| explain_4 "이 성분을 다른 잎에 바르면 거기에도 알을 낳았대요." | F4 | PASS. S9 원문과 정확히 같다. '~대요'로 실험 결과임을 드러낸다 |
| answer_0 "엄마 나비는 발끝으로 맛보고 애벌레 먹이를 골라요." | F2, F3 | PASS |
| answer_1 "물론 입으로도 맛을 느껴요." | F8 | PASS. "발로만 맛본다" 오개념을 막는다. S1 원문 확인 |
| ending "오늘도 교과서 너머로!" | - | PASS |

- knowledge 카드 "암컷 나비는 발끝으로 잎을 맛보고 애벌레가 먹을 잎에 알을 낳는다"도 F2, F3과 맞다.
- 쓰지 말라고 한 것들(사람 혀보다 ○배 예민, 헬리코니우스 80개를 모든 나비로 일반화, 수컷 이야기, '혀 대신 발로 먹는다')은 대사와 화면 어디에도 없다.
- 교과 표기: 사용자가 말한 '동물의 한살이'는 2015 단원명이고, 대사에는 단원명이 없다. 업로드 문구(copywriter)에서 단원명을 쓸 때 research 제안대로 "생물의 한살이(2015 개정: 동물의 한살이)"로 적어야 한다.

### WARN: 배추흰나비의 '앞다리'는 근거가 하나
- explain_1은 "앞다리로" 두드린다고 한다. S4는 "legs", S8은 "tarsi"라고만 쓰고, 앞다리라고 밝힌 것은 S3(네발나비 무리)와 S9(배추흰나비, "prothoracic tarsi")다. 배추흰나비 앞다리 감각털이 알 낳기와 관련된다는 점은 S9 초록이 직접 뒷받침하므로 틀린 말은 아니다. 다만 research F2의 출처 칸(S3, S4, S5)에는 S9가 빠져 있고, S4 원문은 '앞다리'라고 하지 않는다. 기록만 남긴다.

## 2. 자막: PASS
- subtitles.srt의 13개 큐는 script.json의 text와 글자, 줄바꿈까지 모두 같다(스크립트로 비교했다).
- 모든 큐가 2줄 이하이고, 가장 긴 줄은 "맛을 느끼는 작은 털이 있어요."(공백 포함 17자)로 렌더에서 자막 상자 안에 여유 있게 들어간다.
- hl 단어는 모두 대사 안에 있고, 렌더에서 노랑이 정확한 글자에 들어간 것을 확인했다(발로 맛을, 배추흰나비, 알을 낳고, 아무 잎이나, 맞는 잎, 작은 털, 톡톡, 발끝으로 맛보는, 쓴맛 성분, 다른 잎, 애벌레 먹이, 입으로도).
- 오탈자, 띄어쓰기 오류를 찾지 못했다("길러 봤죠", "알아볼까요", "두드려요", "낳았대요" 모두 맞다).

## 3. 음성: PASS (청취 검수 필요)
- voice.json의 `say` 13개는 자막 text에서 줄바꿈만 뺀 것과 같다. 대사에 숫자가 없어 한글 풀어쓰기 대상이 없다.
- 엔진과 목소리는 edge-tts ko-KR-SunHiNeural, +12%로 채널 고정값과 같다.
- qa.py: 나레이션 싱크 최대 지연 0ms(13줄), 나레이션 겹침 없음.
- **실제 발음은 듣지 못했다(청취 검수 필요).** 특히 "배추흰나비", "발끝으로"(발끄트로), "톡톡", "낳았대요"(나앋때요), "느껴요"의 발음과 끊어 읽기, ding 2회가 들리는지 사람이 확인해야 한다.

## 4. 그래픽: PASS
- 브랜드 고정 요소: HUD 로고와 EXP 바(구간마다 차오름), 누리(hook, basics, answer, ending), "누리" 이름표가 붙은 자막 상자, 엔딩의 ★ KNOWLEDGE +1, 지식 카드(script의 knowledge와 같은 문장), 환호하는 누리, "오늘도 교과서 너머로!"가 모두 있다(49.5s). twist·explain에는 누리가 없지만 지난 에피소드와 같은 방식이다.
- 픽셀 선명도: 원본 크롭에서 최근접 확대로 계단 경계가 또렷하고 블러가 없다.
- 사실 표현:
  - **배추흰나비 다리 6개**: 25s 크롭에서 진한 다리 3개(앞쪽)와 회색 다리 3개(뒤쪽)가 모두 잎에 닿아 있고, 끝은 발바닥이 아닌 가는 마디와 발톱 픽셀이다. 네발나비식 솔 앞다리가 없다. art.py 헤더 규칙(6개 모두 걷는 다리, bfly_tap은 앞다리 한 쌍만 들기)과 일치한다.
  - 날개는 흰색에 앞날개 끝 회색 점으로 배추흰나비답게 그렸다.
  - 21s, 29s 돋보기 컷은 다리 끝 마디의 털을 보여 주고, 맛 감각이 '다리 끝'이라는 대사와 맞다.
  - 37s '다른 잎'(남색으로 칠한 잎)에 알(노랑)이 놓인다. 45~46s 꽃 위에서 갈색 대롱 입이 펴져 꽃에 닿고, 라벨 "입으로도 맛봐요"가 붙는다. answer_1과 맞다.
  - 9s 한살이 아이콘(알→애벌레→번데기→나비)이 순서대로 켜진다.
- qa/ 스틸: explain.png는 날아 들어오는 나비가 화면 오른쪽 끝에 걸린 순간이다. 내가 뽑은 37s 프레임에서는 나비가 화면 안에 다 들어와 있어 진입 동작의 중간 순간으로 본다. 다른 스틸에는 겹침, 잘림이 없다.
- **WARN, 체크리스트 글꼴과 외곽선** (animator가 스스로 지적한 부분, 확인했다): answer① 체크리스트 "+ 발끝으로 맛보기", "+ 애벌레 먹이 고르기"는 scenes.json에서 `"font": "sans"`인데 파랑 글자에 두꺼운 어두운 외곽선이 붙어 무거워 보이고, 같은 영상의 라벨 "배추의 쓴맛 성분", "입으로도 맛봐요"(픽셀 글꼴)와 글꼴이 다르다. 원본 해상도에서 읽히므로 FAIL은 아니다. 지난 에피소드(velcro-burdock)와 같은 지적이다.
- **WARN, 감각털 반짝임 점이 작다**: 29s 돋보기 안의 hair_glow 점과 33s 잎 위 맛 점(taste_dot)은 휴대폰 화면에서 몇 픽셀짜리 점으로만 보인다. '털이 맛을 느낀다'는 신호로는 약하지만 자막과 라벨이 뜻을 전하므로 승인에 영향은 없다.

## 5. 기술: PASS
- `python tools/qa.py butterfly-taste-feet`를 직접 실행한 결과는 15/15 PASS다. mp4, H.264, AAC, 1080×1920, 30/1 fps, yuv420p, 50.94s(45~55초 안), -16.93 LUFS, true peak -5.98 dBTP, 나레이션 싱크 최대 지연 0ms(13줄), 프레임 1528/1528, 나레이션 겹침 없음, 고정 엔딩 대사(콘솔 인코딩 때문에 글자가 깨져 보이지만 판정은 PASS, srt 마지막 큐로 직접 확인), 자막 큐 13개, 에셋 모두 있음.
- timeline.json 구간: hook 0~3.1s, basics 3.1~11.3s, twist 11.3~19.0s, explain 19.0~39.3s, answer 39.3~46.9s, ending 46.9~50.9s.
- WARN: basics가 STYLE_GUIDE 목표(3~10초)보다 약 1.3초 늦게 끝나고, 그만큼 뒤 구간이 밀렸다. 총 길이는 50.9초로 목표에 가까워 시청 흐름에는 문제가 없다.

## 6. 라이선스: WARN
- 폰트: public/brand/fonts/에 Galmuri11-Bold와 Pretendard-ExtraBold가 있다. 둘 다 SIL OFL 1.1이라 영상에 넣고 상업적으로 써도 된다(STYLE_GUIDE). 다만 폴더에 OFL.txt 라이선스 파일이 없다(채널 공통 WARN).
- BGM과 효과음: scenes.json에는 brand/audio/의 blip(8회), whoosh(2회), ding(2회).wav만 쓰였고 외부 URL은 0개다. STYLE_GUIDE와 tools/chiptune.py 기준으로 자체 합성 음원이다.
- TTS: edge-tts는 상업적 이용 조건이 명확하지 않다(STYLE_GUIDE). 수익화 전에 상업 라이선스 TTS로 바꿔야 한다(채널 공통 WARN).
- 그림: 교과서 삽화나 사진을 따라 그린 흔적은 없다. 모든 에셋이 art.py로 생성된다.

## 수정 요청 (모두 선택 사항, 승인에는 영향 없음)
- **researcher**: research.md F2의 출처 칸에 S9("prothoracic tarsi", 배추흰나비 암컷 앞다리)를 더하고, S4 원문은 'legs'라고만 쓴다고 적는다.
- **animator / pixel-artist**: 체크리스트 행의 외곽선을 1px 줄이거나 글자색을 진한 남색으로 바꾸고, 다른 라벨과 글꼴을 맞출지 정한다. hair_glow·taste_dot을 한 단계 키우거나 깜빡임을 길게 해 휴대폰에서도 보이게 한다.
- **writer / animator**: 다음 에피소드부터 basics를 목표 길이(약 7초) 안에 맞춘다. 이번 영상은 고칠 필요 없다.
- **copywriter**: 업로드 문구에 단원명을 쓸 때 "생물의 한살이(2015 개정: 동물의 한살이)"로 적고, "발로만 맛본다" 같은 과장을 쓰지 않는다.
- **사람(채널 운영)**: 청취 검수를 하고, 수익화 전에 TTS를 바꾸고, fonts 폴더에 OFL.txt를 추가한다.

## 미확인
- 실제 청취(발음, ding이 들리는 정도, BGM 덕킹 체감).
- S2, S5(PDF 본문 추출 실패), S6, S7, S10~S16 원문. 대본의 '무'(basics_1)는 S10, 교과 연결은 S12~S14에 기대지만 직접 열지 않았다.
- 2022 개정에서 '생물의 한살이'를 몇 학년 몇 학기에 배우는지(research도 확인하지 못함).
- 업로드와 커밋은 하지 않았다.
