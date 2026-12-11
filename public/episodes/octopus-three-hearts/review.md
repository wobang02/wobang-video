VERDICT: APPROVED

(2회차 재검수 결과. 아래 1회차 기록은 당시 REJECTED 판정 근거로 남겨 둔다. 최신 판정은 맨 아래 "2회차 재검수"를 본다.)

# 검수: 심장이 무려 3개나 있는 동물의 정체는? (octopus-three-hearts)

검수일 2026-12-11. 대상: renders/octopus-three-hearts.mp4 (51.07초), script.json, subtitles.srt, audio/voice.json, qa/*.png, 그리고 렌더에서 직접 뽑은 프레임 6장(20, 24, 28, 31.5, 40, 46.3초).

| 항목 | 판정 |
|---|---|
| 1. 사실 | PASS (+ WARN 3) |
| 2. 자막 | **FAIL** (띄어쓰기 1건) |
| 3. 음성 | PASS (청취 검수 필요) |
| 4. 그래픽 | PASS (+ WARN 1) |
| 5. 기술 | PASS |
| 6. 라이선스 | PASS (+ WARN 1: TTS, 채널 공통) |

## 1. 사실: PASS (+ WARN 3)

### 원문 직접 재확인 (3개 출처)
- **S9 Wells et al. 1987, J. Exp. Biol. 131:175 (Crossref 초록)**: "Jet propulsion is accompanied by cardiac arrest.", 산소 부채 "quite small (≈22 mlO2/kg)", "jet-propelled movement is impossible for distances of more than a few metres." 초록 문맥은 운동 중 심박출 증가를 "systemic heart"가 맡는다는 내용이다. F6, F7과 맞다.
- **S2 BBC Science Focus (Helen Scales)**: "one pumps blood around the body; the other two pump blood to the gills", "Haemocyanin is less efficient than haemoglobin as an oxygen transporter", "The three hearts help to compensate for this by pumping blood at higher pressure", 이유 앞에 "probably"가 붙는다. 헤엄칠 때 심장이 멈춘다는 말은 이 글에 없다. F1, F3, F5와 맞다.
- **S6 Wikipedia 'Octopus'**: "a systemic or main heart that circulates blood around the body and two branchial or gill hearts", "The systemic heart becomes inactive when the animal is swimming. Thus, the octopus loses energy quickly and mostly crawls." [30][28]. F1, F6, F7과 맞다.

### 대사별 대조
| 대사 | F | 판정 |
|---|---|---|
| hook "심장이 무려 3개나 있는 동물의 정체는?" | F1 | PASS (WARN 아래 참고) |
| basics "우리 심장은 하나, 피를 온몸으로 보내요." | 없음 | WARN |
| twist "그런데 문어는 심장이 3개예요." / "왜 3개나 필요할까요?" | F1 | PASS |
| explain "작은 심장 2개는 피를 아가미로 보내요." | F1, F2 | PASS |
| explain "산소를 받은 피는 큰 심장이 온몸으로 보내요." | F1, F2 | PASS |
| explain "사람 피는 철이 든 단백질을 써서 빨개요." | F4 | PASS |
| explain "문어 피는 구리가 든 단백질을 써서 파래요." | F3, F4 | PASS |
| explain "이 구리 단백질은 산소를 덜 잘 날라요." | F5 | PASS. '덜 효율적'만 말하고 좋다·나쁘다 평가는 하지 않는다 |
| answer "과학자들은 심장 3개가 세게 밀어 메운다고 봐요." | F5 | PASS |
| answer "물을 뿜을 땐 큰 심장이 멈춰서 주로 기어 다녀요." | F6, F7 | PASS (사실). 문장 구조는 WARN, 띄어쓰기는 2번 항목 FAIL |
| ending 지식 카드 "문어는 심장이 3개, 피는 파란색 (구리가 든 헤모시아닌)" | F1, F3 | PASS |

### 요청받은 쟁점별 판단
- **체심장만 제트 추진 때 멈춤**: PASS. S9는 "jet propulsion"과 "cardiac arrest"를 말하고, S6은 "systemic heart"가 "inactive"가 된다고 쓴다. 대사는 "물을 뿜을 땐 큰 심장이"라고 해서 범위를 제트 추진과 체심장으로 한정했다. 화면(answer, 40초 이후)도 큰 하트만 회색으로 바뀌고 작은 하트 2개는 그대로다. 멈추는 시간은 숫자로 쓰지 않았다. 오개념 메모와 맞다.
- **F5 "~라고 본다"**: PASS. S2는 'compensate'를 단정형으로 쓰지만 이유 앞에는 "probably"를 붙인다. "과학자들은 … 메운다고 봐요"는 research.md의 단정 금지 규칙을 지킨다. 화면 라벨 "과학자들의 설명"도 같은 뜻이다. "메운다"의 목적어(산소를 덜 나르는 약점)가 생략됐지만, 바로 앞 대사가 "덜 잘 날라요"라서 문맥으로 이해된다.
- **basics "우리 심장은 하나"가 F번호 없이 쓰임**: WARN. 사람 심장이 1개이고 피를 온몸으로 보낸다는 것은 교과 연결 [6과04-02]의 내용이고 틀린 말은 아니다. 다만 research.md에 F번호와 출처가 없어서 대사 대조 규칙의 빈칸이다. 엄밀히 말하면 사람 심장은 폐로도 피를 보낸다(우심실). 하지만 "온몸으로 보낸다"는 초등 교과 수준의 단순화이고, 거짓으로 읽히지 않는다. 사실 오류가 아니어서 FAIL로 보지 않았다.
- **answer_1의 인과 표현 "물을 뿜을 땐 큰 심장이 멈춰서 주로 기어 다녀요"**: 사실은 PASS, 문장은 WARN. 인과(제트 때 체심장 정지 → 금방 지침/몇 미터 못 감 → 주로 기어 다님)는 S6의 "Thus, the octopus loses energy quickly and mostly crawls"와 S9의 "impossible for distances of more than a few metres"가 함께 뒷받침한다. 그러나 문장이 "물을 뿜을 땐 … 기어 다녀요"로 묶여 있어 글자 그대로 읽으면 "물을 뿜는 동안 기어 다닌다"로 읽힌다. 중간 고리('그래서 멀리 못 가서')도 빠졌다. 화면은 뿜기 다음에 기어가기를 보여 주므로 영상에서는 덜 헷갈리지만, 어린이 시청자가 듣기에는 시간절('땐')과 습관('주로')이 한 문장에 섞여 있다. 자막 수정(2번 FAIL)을 할 때 함께 고친다.
- **hook "동물의 정체는?"**: WARN(경미). F8에 따르면 오징어 등 다른 두족류도 심장이 3개라서 답이 문어 하나만은 아니다. 대본은 "문어만"이라고 말하지 않으므로 오류는 아니다. 다만 제목·설명·캡션에서 "유일한" 같은 단정은 쓰지 않는다.

## 2. 자막: FAIL
- subtitles.srt 12개 큐와 script.json text 12줄이 글자 단위로 일치한다. 모두 2줄 이하다.
- 강조 단어(3개, 온몸으로, 문어, 아가미, 큰 심장, 철, 구리, 파래요, 덜 잘, 세게 밀어, 멈춰서, 기어 다녀요)는 각 줄의 핵심어에 맞게 들어갔다. 스틸에서도 노랑으로 보인다.
- **FAIL: "기어 다녀요" → "기어다녀요"**. 표준국어대사전에 '기어-다니다'가 한 단어 동사("기어서 이리저리 다니다")로 올라 있다(kdict.korean.go.kr에서 검색, 결과 1개). 한 단어이므로 붙여 써야 한다. 교육 채널의 화면 자막이므로 맞춤법 오류로 판정한다. 같은 표기가 script.json의 hl과 지식 문맥에도 있다.
- 나머지 띄어쓰기('덜 잘', '빨개요', '파래요', '3개예요', '필요할까요')는 이상 없다.

## 3. 음성: PASS (청취 검수 필요)
- voice.json의 say 12개가 자막과 같은 뜻이다. 숫자는 "세 개", "두 개"로 풀어 썼다. "Fe/Cu" 같은 기호는 대사에 없다.
- 엔진 edge-tts ko-KR-SunHiNeural, rate +12%. 실제 발음(예: '빨개요', '헤모시아닌'은 대사에 없음, '메운다고')은 들어 보지 못했다. **청취 검수 필요**.

## 4. 그래픽: PASS (+ WARN 1)
qa/ 스틸 6장과 렌더 프레임 6장을 직접 봤다.
- 고정 요소: 좌상단 "교과서 너머" 배지, EXP 바(진행에 따라 증가), 누리 자막 상자, 엔딩 KNOWLEDGE +1과 지식 카드, 누리 환호, "오늘도 교과서 너머로!"가 모두 있다.
- 연출과 사실이 맞다. 큰 심장 1개와 작은 심장 2개를 크기로 구분했다. 아가미 단면도에 "아가미 심장 ×2"와 "몸 심장" 라벨이 있다. 철(Fe)/빨강/사람, 구리(Cu)/파랑/문어 비교가 있다. 트럭 상자는 4개 대 3개로 차이를 작게 그려 배수로 읽히지 않는다. answer에서는 큰 하트만 회색이고 작은 하트는 그대로다. 마지막에 "주로 기어서 이동" 장면이 나온다.
- 겹침과 잘림은 없다. 라벨은 어두운 판 위 노랑·흰 글씨라 읽힌다. 픽셀은 선명하다.
- **WARN**: 바다 배경(bg_sea) 맨 위 밝은 하늘색 띠 위의 노란 "EXP" 글자는 대비가 낮다(hook, twist, answer). 엔진 고정 요소라 이번에 막지는 않는다. 다음에는 배경 상단 띠를 조금 어둡게 하는 것이 좋다.

## 5. 기술: PASS
`python tools/qa.py octopus-three-hearts`를 직접 실행했다. TECH QA: PASS.
- mp4, H.264, AAC, 1080×1920, 30fps, yuv420p, 51.07초(45~55)
- -16.58 LUFS, true peak -6.09 dBTP
- 나레이션 싱크 최대 지연 0ms(12줄), 프레임 수 1532/1532, 나레이션 겹침 없음, 엔딩 고정 대사, SRT 12큐, 에셋 모두 있음

## 6. 라이선스: PASS (+ WARN 1)
- 폰트: Galmuri11-Bold, Pretendard-ExtraBold. 둘 다 SIL OFL 1.1이다(STYLE_GUIDE 기준. 라이선스 원문은 이번에 다시 열지 않았다).
- BGM과 효과음: public/brand/audio(bgm, blip, ding, whoosh, powerup)를 쓰고, 모두 tools/chiptune.py로 직접 합성했다.
- 그림: 에셋은 모두 art.py로 생성했다. 외부 이미지는 쓰지 않았다.
- **WARN**: edge-tts(ko-KR-SunHiNeural)는 상업적 이용 조건이 분명하지 않다. 수익화 전에 상업 라이선스가 있는 TTS로 바꿔야 한다(채널 공통).

## 수정 요청
1. **writer (필수, FAIL 해결과 WARN 해소)**: script.json `answer[1]`을 고친다. 붙여 쓰기와 시간절·습관 혼동을 한 번에 해결한다. 예:
   - text `"물을 뿜으면 큰 심장이 멈춰서\n평소엔 주로 기어다녀요."`, say `"물을 뿜으면 큰 심장이 멈춰서 평소엔 주로 기어다녀요."`, hl `["멈춰서", "기어다녀요"]`, facts `["F6", "F7"]`
   - 길이는 지금과 비슷하게 유지한다(총 55초 이하). 줄을 둘로 나누지 않는다.
2. **sound-director / animator (필수)**: 대사 길이가 바뀌므로 `python tools/produce.py octopus-three-hearts --from tts`로 다시 만든다. 그다음 answer 장면의 line 1 기준 키프레임(회색 하트 → 기어가기 전환)과 ding(off 4.0) 위치를 새 실측에 맞춰 다시 계산한다.
3. **researcher (권장, WARN)**: research.md에 사람 심장 1개가 피를 온몸으로 보낸다는 F번호(예: F9)를 추가하고 출처(교과서 또는 공신력 있는 의학·교육 자료)를 붙인다. 그리고 script.json basics의 facts에 연결한다.
4. **copywriter (참고, WARN)**: 제목·설명·캡션에서 "심장이 3개인 유일한 동물"처럼 쓰지 않는다. 오징어 등 두족류도 3개다(F8).
5. **pixel-artist (참고, WARN)**: 다음 바다 배경부터는 상단 띠 색을 어둡게 해서 EXP 글자 대비를 확보한다. 이번 에피소드에서는 필수가 아니다.

## 미확인
- 실제 나레이션 발음과 억양(청취 검수 필요)
- S1, S3, S4, S5, S7, S8 원문(이번에는 S2, S6, S9만 직접 열었다)
- 교과 성취기준 고시 원문(research.md도 2차 페이지로만 확인했다고 적어 둠)

---

# 2회차 재검수 (2026-12-11): APPROVED

| 항목 | 판정 |
|---|---|
| 1. 사실 | PASS (+ WARN 2: basics F번호 없음, hook 두족류 범위) |
| 2. 자막 | PASS (1회차 FAIL 해소) |
| 3. 음성 | PASS (청취 검수 필요) |
| 4. 그래픽 | PASS (+ WARN 1: EXP 대비) |
| 5. 기술 | PASS |
| 6. 라이선스 | PASS (+ WARN 1: TTS, 채널 공통) |

## 확인한 내용
- **script.json answer[1]**: text `"물을 뿜으면 큰 심장이 멈춰서\n평소엔 주로 기어다녀요."`, hl `["멈춰서", "기어다녀요"]`, facts `["F6", "F7"]`. '기어다니다'를 붙여 써서 표준국어대사전 표제어와 맞다. '평소엔'이 들어가 '물을 뿜는 동안 기어 다닌다'는 오독이 사라졌다. 사실 근거(S6 "inactive when … swimming. Thus … mostly crawls", S9 "cardiac arrest" 그리고 "a few metres")와도 맞다. 1회차 문장 WARN도 해소됐다.
- **subtitles.srt 11번 큐**: 42.632–47.326초, 위와 같은 두 줄. 12번 엔딩 큐는 48.426초. 큐는 모두 12개이고 script.json과 일치한다.
- **audio/voice.json answer_1**: say가 script의 say와 글자 단위로 같다(코드로 비교했다). 길이 4.344초. 새 발음, 특히 '기어다녀요'와 '평소엔'은 **청취 검수 필요**.
- **scenes.json answer sfx**: ding은 line 1, off 4.3333초(= 46.965초)다. timeline의 speechDur 130프레임(4.333초)이 끝나는 지점과 같고, ending powerup(48.43초)과 겹치지 않는다. storyboard.md 효과음 표의 "off 4.0"과 "46.63초"는 옛 값이라 문서만 맞지 않는다. 영상에는 영향이 없다(아래 WARN).
- **렌더 프레임(원본 1080×1920) 43.0, 44.5, 46.5, 47.3초**:
  - 43.0초: 물을 뿜는 장면에서 큰 하트가 바뀌는 중이다. 자막은 한 글자씩 나오는 중이다.
  - 44.5초: 큰 하트만 회색이고 작은 하트 2개는 빨강이다. "몸 심장 멈춤" 라벨이 보이고, 자막 두 줄이 모두 보인다.
  - 46.5초: 바닥을 기어가는 장면이다. 큰 하트가 다시 빨강이고 "주로 기어서 이동" 라벨이 있다.
  - 47.3초: 누리가 환호하고 문어가 기어간다.
  - 네 프레임 모두 겹침이나 잘림이 없고 자막 상자 안에 두 줄이 들어간다.
- **기술**: `python tools/qa.py octopus-three-hearts`를 직접 다시 실행했다. TECH QA: PASS. 51.44초, 1543/1543프레임, -16.61 LUFS, true peak -5.69 dBTP, 싱크 지연 0ms(12줄), SRT 12큐, 1080×1920, 30fps, H.264/AAC, yuv420p.

## 남은 WARN (승인 사유)
1. basics "우리 심장은 하나, 피를 온몸으로 보내요."에 F번호가 없다. 교과 수준의 일반 사실이라 오류는 아니다. researcher가 다음 정리 때 F번호와 출처를 붙이면 된다.
2. hook "동물의 정체는?": 오징어 등 두족류도 심장이 3개다(F8). copywriter는 "유일한" 같은 표현을 쓰지 않는다.
3. 바다 배경 상단 하늘색 띠 위의 노란 "EXP" 글자는 대비가 낮다(엔진 고정 요소). 다음 바다 배경에서 pixel-artist가 상단 띠를 어둡게 하면 된다.
4. storyboard.md 효과음 표의 ding 값(off 4.0, 46.63–47.06초)과 answer 시간(38–46)이 옛 값이다. 실제 값은 scenes.json의 4.3333이다. 문서만 다르고 영상에는 영향이 없다. sound-director가 문서를 고치면 된다(선택).
5. edge-tts의 상업적 이용 조건이 분명하지 않다(채널 공통).

FAIL이 없으므로 승인한다. 업로드는 사용자가 승인한 뒤 사람이 직접 한다.

## 미확인
- 새 answer_1 나레이션의 실제 발음(청취 검수 필요)
- 출처 S1, S3, S4, S5, S7, S8 원문(1회차와 같음)
