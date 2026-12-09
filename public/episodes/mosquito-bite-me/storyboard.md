# 스토리보드: 모기는 왜 나만 물까?

목표 시간 기준이다. 실측 타이밍은 TTS 후 `timeline.json`을 따른다.

| 장면 | 목표 시간 | 대사 (노랑 = 강조) | 화면(배경·오브젝트·움직임) | 강조 | 효과음 |
|---|---|---|---|---|---|
| hook | 0–3 | 모기는 왜 **나만** 물까요? | 여름밤 방 안(어두운 남색 벽, 창밖 달). 누리 옆에 친구 실루엣 2명. 모기 한 마리가 지그재그로 날아와 누리 팔에 앉는다. 누리 머리 위 '?' | 나만 | blip |
| basics | 3–10 | 피를 빠는 모기는 **암컷뿐**이에요. / **알을 만드는** 데 피 속 영양분이 필요하거든요. | ①모기 두 마리 나란히: 왼쪽 수컷(꽃 위에 앉음), 오른쪽 암컷. 암컷에 '암컷' 라벨과 빨간 핏방울 아이콘이 반짝인다(수컷 비교는 이 한 컷으로 끝) ②핏방울 → 화살표 → 알 무더기 아이콘, 라벨 "알 재료" | 암컷뿐, 알을 만드는 | whoosh |
| twist | 10–18 | 그런데 같이 있어도 유독 **더 물리는** 사람이 있죠. / 모기는 사람을 **어떻게** 고르는 걸까요? | ①누리와 친구 2명이 나란히 서 있다. 누리 팔에만 빨간 물린 자국 3개가 차례로 뽁뽁 생긴다(친구는 1개 또는 0개) ②모기가 세 사람 위를 빙빙 돌다 멈추고 큰 '?' | 더 물리는, 어떻게 | whoosh, blip |
| explain | 18–38 | 모기는 멀리서 먼저 숨 속 **이산화탄소**를 느껴요. / 그리고 **체온**과 **몸 냄새**를 함께 써서 사람을 찾아요. / 그런데 몸 냄새는 **사람마다** 달라요. / 피부 기름과 **피부 세균**이 나만의 냄새를 만들거든요. / 한 연구에서 잘 물리는 사람은 **카복실산**이 많은 편이었어요. | ①화면 오른쪽 멀리 모기, 왼쪽 누리의 입에서 회색 점선 구름(CO₂)이 퍼진다. 모기 더듬이(깃털 모양)가 깜박이며 모기가 다가온다. 라벨 "CO₂" (거리 숫자 쓰지 않음) ②누리 몸에서 주황 열 물결(체온)과 초록 점 냄새 구름이 함께 올라온다. 아이콘 3개 "숨·체온·냄새"가 나란히 켜진다 ③누리와 친구의 냄새 구름 색이 다르다(초록/보라) ④피부 확대: 노란 기름 방울 위를 작은 세균 점들이 움직이고, 위로 냄새 구름이 피어난다. 라벨 "피부 기름 + 세균 = 나만의 냄새" ⑤누리 냄새 구름에 "카복실산" 라벨, 막대그래프 두 개(누리 쪽 조금 더 높음). 하단 작은 라벨 "경향(한 연구)" — 원인이라는 표현·100배 수치 쓰지 않음 | 이산화탄소, 체온, 몸 냄새, 사람마다, 피부 세균, 카복실산 | whoosh, blip |
| answer | 38–46 | 정리하면, 잘 물리는 사람은 **피부 냄새**가 모기 취향이에요. / O형이라 잘 물린다는 말은 **근거가 약해요**. | ①모기가 누리 냄새 구름 쪽으로 하트를 띄우며 날아간다. 체크리스트 "+ 숨·체온·냄새로 찾는다", "+ 피부 냄새는 사람마다 다르다" 차례로 등장, 누리 환호 ②"O형?" 카드가 뜨고 그 위에 "근거 약함" 도장이 쾅 찍힌다(X 표시나 '거짓' 단정은 쓰지 않음) | 피부 냄새, 근거가 약해요 | whoosh, ding |
| ending | 46–50 | 오늘도 교과서 너머로! | 고정 엔딩: KNOWLEDGE +1, 지식 카드 "모기는 숨·체온·냄새로 사람을 찾고, 피부 냄새는 사람마다 다르다", 누리 환호 | - | powerup |

## 실측 나레이션 (tts.py, edge-tts `ko-KR-SunHiNeural` +12%)
- 총 52.80초(1584프레임). 장면: hook 0.00–3.13 / basics 3.13–10.40 / twist 10.40–18.33 / explain 18.33–39.60 / answer 39.60–48.80 / ending 48.80–52.80
- 대사 길이(초): hook 2.59 / basics 2.76, 3.43 / twist 3.84, 3.05 / explain 3.86, 3.91, 2.95, 4.03, 4.70 / answer 4.61, 3.55 / ending 2.30
- 발음: "O형"은 say "오형"으로 읽는다. "이산화탄소", "카복실산"은 한글 표기라 그대로 읽힌다(say 불필요). 화면의 "CO₂"는 대사에 없다.

## 효과음 계획 (sound-director)
- 엔진(`src/Short.tsx`) 자동음: 0프레임 blip, hook 외 장면 시작 whoosh(0.2), ending 시작 powerup(0.35). 표의 whoosh(장면 전환)·powerup은 이것이므로 scenes.json에 다시 넣지 않는다.
- 추가 효과음은 발화가 없는 구간에만 둔다. off는 해당 line 시작 기준이다. audio/*.mp3를 무음 검출(-40dB, 0.12s)로 재서 발화 종료 + 0.15초에 두었고, 효과음 길이(blip 0.10s, whoosh 0.35s, ding 0.43s)가 다음 대사 시작이나 다음 장면 자동 whoosh 전에 끝나는 것을 timeline.json 프레임으로 확인했다. 나레이션이 바뀌면 다시 잰다.
  - hook line0 발화 종료 1.77s → blip 1.92 (누리 머리 위 '?', basics 자동 whoosh 3.03)
  - basics line0 종료 1.95s → whoosh 2.10 (①→② 전환, 2.45에 끝남, 다음 대사 3.00)
  - twist line0 종료 3.04s → blip 3.19, 3.44, 3.69 (물린 자국 뽁뽁뽁, 3.79에 끝남, 다음 대사 4.10) / line1 종료 2.24s → blip 2.39 (큰 '?', explain 자동 whoosh 3.50)
  - explain line0 종료 3.06s → blip 3.21 (더듬이 깜박·CO₂ 라벨, 다음 대사 4.13) / line1 종료 3.12s → blip 3.27, 3.47, 3.67 (숨·체온·냄새 아이콘 3개 차례로, 3.77에 끝남, 다음 대사 4.13) / line2 종료 2.14s → whoosh 2.29 (③→④ 피부 확대, 2.64에 끝남, 다음 대사 3.20) / line4 종료 3.88s → ding 4.03 (막대그래프 완성, 4.46에 끝남, answer 자동 whoosh 5.17)
  - answer line0 종료 3.81s → ding 3.96 (체크리스트 둘째 줄 완료, 4.39에 끝남, 다음 대사 4.87) / line1 종료 2.74s → blip 2.89 ("근거 약함" 도장 쾅, ending 자동 powerup 4.00)
- 볼륨: blip 0.25, whoosh 0.25, ding 0.2(채널 기준 0.2~0.35). loudness(-18~-11 LUFS)와 true peak(≤ -1 dBTP)는 렌더 후 qa.py로 확인한다.
- 애니메이션(animator)은 위 시점에 해당 동작이 나오게 맞춘다. 물린 자국 3개는 twist line0 off 3.19·3.44·3.69, 아이콘 3개는 explain line1 off 3.27·3.47·3.67, 도장은 answer line1 off 2.89.
- scenes.json에 넣을 값:
  - hook: `"sfx": [{"src": "brand/audio/blip.wav", "line": 0, "off": 1.92, "volume": 0.25}]`
  - basics: `"sfx": [{"src": "brand/audio/whoosh.wav", "line": 0, "off": 2.10, "volume": 0.25}]`
  - twist: `"sfx": [{"src": "brand/audio/blip.wav", "line": 0, "off": 3.19, "volume": 0.25}, {"src": "brand/audio/blip.wav", "line": 0, "off": 3.44, "volume": 0.25}, {"src": "brand/audio/blip.wav", "line": 0, "off": 3.69, "volume": 0.25}, {"src": "brand/audio/blip.wav", "line": 1, "off": 2.39, "volume": 0.25}]`
  - explain: `"sfx": [{"src": "brand/audio/blip.wav", "line": 0, "off": 3.21, "volume": 0.25}, {"src": "brand/audio/blip.wav", "line": 1, "off": 3.27, "volume": 0.25}, {"src": "brand/audio/blip.wav", "line": 1, "off": 3.47, "volume": 0.25}, {"src": "brand/audio/blip.wav", "line": 1, "off": 3.67, "volume": 0.25}, {"src": "brand/audio/whoosh.wav", "line": 2, "off": 2.29, "volume": 0.25}, {"src": "brand/audio/ding.wav", "line": 4, "off": 4.03, "volume": 0.2}]`
  - answer: `"sfx": [{"src": "brand/audio/ding.wav", "line": 0, "off": 3.96, "volume": 0.2}, {"src": "brand/audio/blip.wav", "line": 1, "off": 2.89, "volume": 0.25}]`
- 라이선스: 나레이션은 edge-tts(`ko-KR-SunHiNeural`, +12%)다. 상업적 이용 조건이 명확하지 않으므로 수익화 게시 전 상업 라이선스 TTS로 바꿔야 한다. 효과음과 BGM은 `tools/chiptune.py`로 합성한 자체 음원이다.

## 작화 주의
- 모기는 한 종으로 통일해 그린다. 화면에 종 이름을 쓰지 않는다(카복실산 연구=이집트숲모기, 세균 연구=말라리아모기로 서로 다르다).
- 'CO₂'는 더듬이 쪽, 냄새는 주둥이 옆 짧은 촉수 쪽에서 반응하게 그리면 CDC 기준에 맞다.
- "나만 노린다" 연출 금지. 친구도 물릴 수 있게(0~1개) 그려 "더 잘 물린다"로 보이게 한다.

사실 근거: basics = F1(·F2는 화면의 수컷-꽃 컷), twist① = F8, twist② = F4, explain① = F3·F6, explain② = F4, explain③ = F7, explain④ = F7·F9, explain⑤ = F7, answer① = F7·F8, answer② = F10 (research.md)
