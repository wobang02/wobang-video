VERDICT: APPROVED

검수일: 2026-12-03 (2회차 재검수). 1회차 결과는 REJECTED였다(그래픽 FAIL 1건). 아래 1회차 기록 중 4번 그래픽과 수정 요청은 이번 2회차 결과로 바꾼다.

승인 사유: 1회차 FAIL이 해소되어 FAIL이 없다. 남은 WARN은 7개이며 모두 승인을 막지 않는다. 사실 표현 3개(얕보지, 전통의 F표기, 봐요), 화면 글꼴 혼용, 장면 타이밍 지연, TTS 청취 미확인, TTS 상업 라이선스다.

## 2회차 재검수 (2026-12-03)
- 기술: `python tools/qa.py curling-spirit`를 직접 다시 돌렸다. TECH QA: PASS 15/15, 51.90초. qa.json도 pass: true다.
- 대본: script.json, voice.json, research.md는 1회차 이후 수정되지 않았다(수정 시각 확인). subtitles.srt는 다시 생성됐고, 13큐 모두 script.json과 글자 단위로 같다(스크립트로 대조). 1~3번(사실, 자막, 음성) 판정은 1회차와 같다.
- 그래픽 FAIL 해소 → PASS: scenes.json 라벨 9개가 color "y", size 12, font "sans"(Pretendard)로 바뀌었다. 바뀐 라벨은 explain 체크리스트 4개, 저울 라벨 2개, twist "대부분 경기: 선수가 판정", answer "제가 건드렸어요!", "스스로 먼저 밝히기"다. qa/explain.png를 원본 해상도로 잘라 봤다. "상대를 얕보지 않기", "규칙·전통 지키기", "비열한 승리보다 패배", "기술 + 스포츠맨십"이 모두 바르게 읽힌다. "전통", "상대를"도 정확하다. 렌더에서 14.5초, 42.5초 프레임을 뽑아 twist와 answer 라벨도 확인했다. 겹침이나 잘림은 없다.
- 저울 WARN 5 해소: 32.8초 프레임은 수평이고, 33.6초 프레임에서는 '비열한 승리' 접시가 올라가고 '패배' 접시가 내려앉아 있다. 스토리보드 연출과 같다.
- 새 WARN(글꼴 혼용): STYLE_GUIDE 6절은 화면 라벨에 Galmuri11 Bold를 쓰라고 정한다. 이번에 바뀐 라벨 9개는 Pretendard다. 다른 라벨(RULES, 컬링 정신 제목, START: good curling!, END 등)은 그대로 Galmuri라서, 한 화면 안에 두 글꼴이 섞인다. 가이드 문구와 다르지만 WARN으로 둔다. 이유는 셋이다. 첫째, Pretendard도 브랜드 지정 글꼴(자막용, OFL)이다. 둘째, 엔진 기존 옵션이라 `src/`를 고치지 않았다. 셋째, 승인된 dokdo-sea-lion과 korea-dulle-trail에서도 같은 유형을 WARN으로 처리했다. 픽셀 글꼴로 한글 라벨을 쓰면 1px 외곽선 때문에 획이 메워진다. 이 문제는 채널 공통이므로 STYLE_GUIDE에 '작은 한글 라벨은 sans 허용' 같은 예외 조항을 둘지 사용자가 정해야 한다.

### 남은 WARN (2회차 기준)
1. explain1 "얕보지"는 humble의 의역이다(사용자 교재 문구).
2. '전통'이 F4 문장에 없다. S1 원문으로 사실 근거는 확인했다(researcher 표기 보완 권장).
3. explain4 "품행도 봐요"는 원문 demands보다 약하다(writer 선택 수정).
4. 화면 라벨에 Galmuri와 Pretendard가 섞여 있다(STYLE_GUIDE 6절과 다름, 채널 공통 사안).
5. 장면 시작이 목표 구간보다 1.6~1.9초 늦다(길이는 범위 안).
6. 나레이션 청취 검수가 필요하다(얕보지, 품행, 악수로).
7. edge-tts는 상업적 이용 조건이 불명확하다(채널 공통).
- 해소됨: 1회차 그래픽 FAIL(체크리스트 글자 뭉개짐), 저울 라벨 가독성 WARN, 저울 기울기 미확인 WARN.

---
# 1회차 검수 기록 (REJECTED, 참고용)

검수일: 2026-12-03. 검수 대상: script.json, research.md, audio/voice.json, subtitles.srt, scenes.json, timeline.json, qa/qa.json, qa/*.png, renders/curling-spirit.mp4

반려 사유: FAIL 1개(그래픽). explain 장면 체크리스트 라벨 4줄의 글자가 뭉개져 다른 글자로 읽힌다. 특히 "전통"이 "전동"으로, "상대를"이 "상대믈"로 보인다. 사실, 자막, 기술 항목은 모두 통과했고, scenes.json 색상만 고친 뒤 다시 렌더하면 된다.

## 1. 사실: PASS (WARN 3)
출처 원문 4개를 직접 다시 열었다(2026-12-03).
- S1 World Curling(principles-and-values): 아래 문장을 원문에서 확인했다. "can be found on page one of our rule book and is the foundation of the sport", "Curlers play to win, but never to humble their opponents", "never knowingly break a rule of the game, nor disrespect any of its traditions", "would prefer to lose rather than to win unfairly", 실수로 어긴 것을 알면 가장 먼저 밝힌다는 문장, "good sportsmanship, kindly feeling and honourable conduct".
- S6 Library and Archives Canada: "in most curling games played, curlers still police themselves", "players shake hands before the game and wish one another 'good curling'", "At the end of the game they shake hands again".
- S5 NBC Sports: "players call infractions on themselves", 규칙서 인용 "they will be the first to divulge the breach".
- S7 Wikipedia: "Even at the highest levels of play, players are expected to call their own fouls", 경기 시작 악수와 "good curling".
- S8 Korea Times(AP): "players typically call their own fouls", "shake hands at the end of a match".

대사별 대조:
| 장면 | 대사 | F | 판정 |
|---|---|---|---|
| hook | 컬링 규칙서 첫 장엔 뭐가 있을까요? | F1 | PASS (page one) |
| basics0 | 스포츠맨십, 체육 시간에 배웠죠? | 없음 | PASS. 사실 주장 없음. 학년·단원명 없음 |
| basics1 | 규칙서 맨 앞에 '컬링 정신'을 적어 뒀어요 | F1 | PASS |
| twist0 | 대부분 경기에서 선수가 스스로 판정해요 | F6 | PASS. S6 "in most curling games played, curlers still police themselves"와 같다. "심판이 없다"는 표현은 대사, 화면, 라벨 어디에도 없다 |
| twist1 | 그럼 반칙을 숨기면 어떡하죠? | F6 | PASS. 질문이고 사실 주장이 아니다 |
| explain0 | 비밀은 바로 컬링 정신이에요 | F1, F6 | PASS |
| explain1 | 이기려고 경기하지만, 상대를 얕보지 않아요 | F2 | WARN 1 |
| explain2 | 일부러 규칙을 어기거나 전통을 가볍게 여기지 않아요 | F4 | PASS. 사실 근거는 충분하다(WARN 2는 표기 문제) |
| explain3 | 비열하게 이기기보다 지는 쪽을 택해요 | F3 | PASS. "prefer to lose rather than to win unfairly"와 같은 뜻이다. '비열하게'는 사용자 교재 문구다 |
| explain4 | 기술뿐 아니라 스포츠맨십, 온화한 감정, 품행도 봐요 | F5 | WARN 3 |
| answer0 | 그래서 실수로 규칙을 어기면 스스로 먼저 밝혀요 | F4, F6 | PASS. S1 "inadvertently ... first to divulge"와 같은 뜻이다 |
| answer1 | 경기도 악수로 시작해서 악수로 끝나요 | F7 | PASS. S6와 S8로 교차 확인했다 |
| ending | 오늘도 교과서 너머로! | 없음 | PASS |

- 사용자 자료 "대한컬링연맹, 2024"의 4개 항목은 상대를 얕보지 않음, 규칙·전통 존중, 비열한 승리보다 패배, 스포츠맨십·온화한 감정·품행이다. 네 항목 모두 원문 뜻을 뒤집거나 부풀리지 않는다. 대한컬링연맹 원문 PDF는 researcher도 열지 못했고 나도 열지 않았다(미확인). 영상은 이 문구를 공식 번역이라고 말하지 않는다. 화면에 따옴표 인용이나 출처 표기도 없다. 그러므로 '공식 번역 단정' 위반은 없다.
- 금지 요소를 확인했다. "심판이 없다" 표현, 2026 올림픽 논란, 선수 이름, 국기, 학년·단원명, 벌칙 설명 모두 없다(script.json, scenes.json, art.py, 렌더 프레임에서 확인).
- WARN 1: "얕보지 않아요"는 humble을 의역한 말이다. 원문은 '굴욕을 주다, 망신 주다'에 더 가깝다(research.md도 같은 지적). 사용자 교재 문구이고 뜻이 반대되지는 않으므로 승인을 막지는 않는다.
- WARN 2: '전통'은 F4 문장에 없고 research.md 원문 대조표(S1)에만 있다. 나는 S1 원문 "nor disrespect any of its traditions"를 직접 확인했다. 사실 근거는 충분하고, F번호 추적만 불완전하다.
- WARN 3: "품행도 봐요"의 '봐요'는 원문 "demands"(요구한다)보다 약하다. 심판이 채점한다는 뜻으로 오해될 여지도 조금 있다. "honourable(명예로운)"도 빠졌다. 틀린 말은 아니어서 WARN으로 둔다.

## 2. 자막: PASS
- subtitles.srt 13개 큐의 문구와 줄바꿈이 script.json과 글자 단위로 같다. 모든 큐가 2줄 이하다.
- 오탈자나 띄어쓰기 오류는 없다("적어 뒀어요", "어떡하죠", "기술뿐 아니라" 모두 맞다).
- 강조 단어(첫 장, 스포츠맨십, 컬링 정신, 스스로 판정, 숨기면, 얕보지 않아요, 일부러, 지는 쪽, 스스로 먼저, 악수)는 각 문장의 핵심어다. 렌더 프레임에서도 노란색으로 표시되는 것을 확인했다.

## 3. 음성: PASS (청취 검수 필요)
- voice.json의 say 13개가 자막과 같은 문장이다. basics_1만 작은따옴표를 뺐다. 숫자가 없어 한글로 풀어 쓸 대상도 없다.
- 실제 발음과 억양은 듣지 못했다. 청취 검수가 필요하다. "얕보지[얕뽀지]", "품행[푸맹]", "악수로"를 중점적으로 들어 볼 것.

## 4. 그래픽: FAIL
qa/*.png 6장을 봤다. 렌더에서도 14.5, 25.5, 29.5, 33, 42.5, 44.8, 45.8, 47.4초 프레임을 따로 뽑아 확인했다.
- FAIL: explain 체크리스트 라벨 4개가 흰 종이 위에 있다. "상대를 얕보지 않기", "규칙·전통 지키기", "비열한 승리보다 패배", "기술 + 스포츠맨십"이며, scenes.json에서 color "W", size 12다. 엔진이 모든 text에 1px 검은 외곽선을 넣는데, 흰 글자를 흰 종이 위에 놓으니 외곽선만 남아 획 사이가 메워진다. 그 결과 "전통"은 "전동"으로, "상대를"은 "상대믈"로, "지키기"는 "ㅈ키기"처럼 보인다(qa/explain.png를 확대해 확인). 이 체크리스트는 explain 장면 약 20초 동안 계속 화면에 있는 핵심 그림이다. 같은 크기 12라도 노란색(y) 제목 "컬링 정신"은 깨지지 않으므로, 원인은 크기가 아니라 색이다.
- WARN: 저울 아래 라벨 "비열한 승리", "패배"(W, size 11)도 흰 빙판 위에 있어 같은 문제가 약하게 나타난다. 아직 읽을 수는 있다.
- WARN: 33초 프레임에서는 저울이 수평(scale_level)이다. 스토리보드의 '패배 쪽이 내려앉음'(scale_tilt)이 대사 후반에 나오는지는 프레임 하나만 봐서 확인하지 못했다.
- PASS: twist와 answer 연출이 요청대로다. twist② 초록 팀 선수의 브룸이 노란 스톤에 닿고, 다른 선수 둘은 등을 돌리고 있다. answer① 같은 장면에서 그 선수가 손을 들고 "제가 건드렸어요!"라고 말하며, 라벨은 "스스로 먼저 밝히기"다. 스톤을 치우거나 벌칙을 주는 장면은 없다. twist① 라벨에 "대부분 경기: 선수가 판정"이 들어 있다.
- PASS: answer② 악수 장면에 "START: good curling!"이 나오고 이어서 "END"가 나온다. 누리도 등장한다.
- PASS: 브랜드 고정 요소. 로고 "교과서 너머", EXP 바, 누리 이름표가 붙은 자막 상자가 있다. 엔딩에는 KNOWLEDGE +1, 획득한 지식 카드, 누리 환호, "오늘도 교과서 너머로!"가 있다. 겹침이나 잘림은 없고 스프라이트 픽셀은 선명하다.

## 5. 기술: PASS (WARN 1)
`python tools/qa.py curling-spirit`를 직접 실행했다. 결과는 TECH QA: PASS, 15/15다.
- 1080×1920, 30fps, 51.90초, H.264/AAC, yuv420p, -16.91 LUFS, true peak -5.5 dBTP, 나레이션 싱크 최대 지연 0ms(13줄), 프레임 1557 = 1557, 나레이션 겹침 없음, SRT 13큐.
- WARN: 장면 시작이 브랜드 목표 구간보다 1.6~1.9초씩 늦다(timeline 실측: basics 3.63초, twist 11.8초, explain 19.5초, answer 39.9초, ending 47.9초). 전체 길이가 45~55초 안이고 대사가 끊기지 않으므로 WARN이다.

## 6. 라이선스: PASS (WARN 1)
- 폰트: Pretendard ExtraBold, Galmuri11 Bold. 둘 다 SIL OFL 1.1이고 영상에 넣는 것과 상업적 이용이 허용된다.
- 소리: timeline이 참조하는 효과음은 brand/audio의 blip.wav, ding.wav뿐이다. 여기에 엔진 기본음(whoosh, powerup)과 bgm이 더해진다. 모두 tools/chiptune.py로 직접 합성한 소리다.
- 이미지: art.py로 직접 그린 픽셀아트다. 로고, 국기, 실존 선수, 대표팀 유니폼은 없다.
- WARN: edge-tts(ko-KR-SunHiNeural)는 상업적 이용 조건이 명확하지 않다. 채널 공통 사안이고, 수익화 전에 상업 라이선스가 있는 TTS로 바꿔야 한다.

## 수정 요청
### 필수 (FAIL 해소)
- **animator**: scenes.json의 explain 체크리스트 text 4개를 고친다. 대상은 "상대를 얕보지 않기", "규칙·전통 지키기", "비열한 승리보다 패배", "기술 + 스포츠맨십"이다. color를 "W"에서 제목과 같은 "y"로 바꾸거나, 흰 종이에서 획이 메워지지 않는 다른 팔레트 색으로 바꾼다. 같은 이유로 저울 라벨 "비열한 승리", "패배"도 바꾸기를 권한다. `src/`는 고치지 않는다. 고친 뒤 `python tools/produce.py curling-spirit --from timeline`으로 다시 렌더하고 qa를 다시 돌린다. qa/explain.png를 원본 해상도로 확대해 "전통", "상대를"이 바르게 보이는지 확인한다. make_scenes.py로 scenes.json을 만든다면 생성 스크립트 쪽을 고쳐야 다음 생성 때 되돌아가지 않는다.
- **reviewer(재검수)**: 다시 렌더한 explain 스틸과 33초 전후 저울 기울기를 확인한다.

### 권장 (WARN, 승인을 막지 않음)
- **researcher**: research.md F4에 "전통을 경시하지 않는다(nor disrespect any of its traditions)[S1]"을 추가하거나 별도 F번호를 만든다. 그 뒤 writer가 explain2의 facts를 맞춘다.
- **writer**: explain4 "품행도 봐요"를 "품행도 요구해요" 같은 표현으로 바꾸는 것을 검토한다. 바꾸면 tts부터 다시 생성해야 하므로 선택 사항이다. explain1 "얕보지"는 사용자 교재 문구라 그대로 둬도 된다.
- **copywriter**: 설명문에서 교재 문구를 인용할 때는 "대한컬링연맹, 2024(교재 발췌)"로 표기한다. 원문은 World Curling의 The Spirit of Curling임을 밝힌다. "심판이 없다"는 쓰지 않는다.
- **사람(청취)**: 나레이션 13줄 청취 검수.
