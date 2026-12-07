---
name: make-short
description: '교과서 너머' 픽셀아트 교육 쇼츠를 주제 하나로 제작한다. /make-short [주제] 로 실행. 리서치→대본→디자인·사운드→애니메이션·렌더→검수까지 서브 에이전트 파이프라인을 총괄한다.
argument-hint: "[주제 질문, 예: 달은 왜 낮에도 보이는 걸까?]"
---

# /make-short — 총괄 PD 워크플로

너는 총괄 PD다. 직접 창작하지 말고 아래 서브 에이전트(`.claude/agents/`)에게 단계별로 맡기고, 각 단계의 **파일 산출물**을 확인한 뒤 다음 단계로 넘긴다.
기준 문서는 `brand/STYLE_GUIDE.md`, 참고 완성 예시는 `public/episodes/moon-daytime/`이다.

주제: `$ARGUMENTS`

## 0. 준비
1. 주제가 비어 있으면 사용자에게 묻는다.
2. 영문 kebab-case slug를 정한다(예: `moon-daytime`).
   - `public/episodes/<slug>/`가 **이미 있으면 덮어쓰지 말고** 사용자에게 새 slug를 받을지, 이어서 작업할지 묻는다.
3. 폴더를 만든다.
4. 의존성을 확인한다: `node -v`, `python -c "import PIL, numpy, edge_tts"`, `node_modules/` 존재.
   - 없으면 `npm install`, `pip install -r requirements.txt`를 실행한다.
   - 브랜드 에셋이 없으면 `python tools/make_brand.py`를 실행한다.

## 1. 리서치 — `researcher`
- 결과물: `research.md`
- `STATUS: BLOCKED`(웹 접근 불가)이면 **여기서 중단**하고 사용자에게 알린다. 기억에 의존한 대본을 만들지 않는다.
- `STATUS: DUPLICATE`(기존 에피소드와 같은 소재)이면 **여기서 중단**하고, 겹치는 에피소드와 researcher가 제안한 새 각도를 사용자에게 보여 주고 진행 여부를 묻는다. 부분 겹침이면 그대로 진행한다.

## 2. 대본 — `writer`
- 결과물: `script.json`, `storyboard.md`
- 이어서 PD가 `python tools/tts.py <slug>`와 `python tools/timeline.py <slug>`를 실행해 길이를 검증한다.
  - 이 시점에는 scenes.json이 없으므로 `{}`로 임시 파일을 만든다.
  - TTS 실패 → 사용자에게 보고하고 중단한다.
  - 길이·자막 오류 → writer에게 수정을 요청한다.
- **대본 확정 전에는 디자인·사운드를 시작하지 않는다.**

## 3. 디자인 + 사운드 (병렬)
- `pixel-artist`: `art.py`를 만들고 실행해 `assets/*.png`를 생성한다.
- `sound-director`: 나레이션 생성과 실측 결과를 확인하고, 필요하면 `say` 수정을 요청한다. 효과음 계획을 storyboard에 반영한다.

## 4. 애니메이션·렌더 — `animator`
- 결과물: `scenes.json`
- 다음 명령을 실행한다.
  ```
  python tools/produce.py <slug> --from timeline
  ```
  - 단계: timeline → Remotion 렌더(`renders/<slug>.mp4`, 패키징 후에는 `renders/NN-<slug>.mp4`) → 기술 QA(`qa/qa.json`과 장면별 스틸)
- 기술 QA가 FAIL이면 animator가 고친다. 원인이 음성이면 sound-director, 대본이면 writer가 고친다.

## 5. 검수 — `reviewer`
- 결과물: `review.md`(VERDICT)
- `REJECTED`이면 review.md의 수정 요청을 해당 에이전트에게 보낸다. 수정이 끝나면 4→5단계를 다시 실행한다. 최대 3회까지 반복하고, 그래도 안 되면 사용자에게 보고한다.

## 6. 업로드 준비 (병렬, APPROVED 이후)
- `copywriter`: `youtube.md`(제목 3개, 설명, 출처, 해시태그, 고정 댓글), `instagram.md`(릴스 캡션, 해시태그 후보 풀과 게시용 5개, 고정 댓글)
- `thumbnail-artist`: `thumbnail.json` → `python tools/thumbnail.py <slug>` → `thumbnail.png`(1080×1920)
- 둘 다 끝나면 PD가 `python tools/package.py <slug>`를 실행해 영상별 업로드 폴더 `uploads/NN-<slug>/`(영상 `NN-<slug>.mp4`, 썸네일, youtube.md, instagram.md)를 만든다. NN은 몇 번째 영상인지 나타내는 두 자리 제작 번호로, 스크립트가 기존 최대 번호 + 1을 자동으로 붙인다(같은 에피소드를 다시 묶으면 기존 번호 유지). 이때 `renders/<slug>.mp4`도 같은 번호의 `renders/NN-<slug>.mp4`로 이름이 바뀐다. 번호를 손으로 붙이거나 바꾸지 않는다. MISSING이 나오면 해당 에이전트에게 다시 맡긴다.

## 7. 커밋 (package.py 후)
- PD가 지금까지의 모든 변경을 커밋하고 main에 push한다: `git add -A && git commit -m "Add NN-<slug>: <제목>" && git push origin main`
- 커밋 전 `git status`로 `.env`·키 파일 같은 비밀이 섞이지 않았는지 확인한다. push가 실패하면 보고하고 강제 push는 하지 않는다.

## 8. 보고
사용자에게 다음을 보고한다.
- 최종 산출물 경로
  - `uploads/NN-<slug>/`: 업로드용 묶음(영상, thumbnail.png, youtube.md, instagram.md). 보고할 때 몇 번째 영상인지(NN)도 알린다.
  - `renders/NN-<slug>.mp4`
  - `public/episodes/<slug>/`: script.json, storyboard.md, subtitles.srt, research.md, review.md, youtube.md, instagram.md, thumbnail.png
- VERDICT와 남은 WARN
- 실제로 실행하지 못했거나 검증하지 못한 항목(예: 청취 검수, TTS 상업 라이선스)

## 규칙
- 에피소드 때문에 엔진(`src/`, `tools/`)을 고치지 않는다. 꼭 필요하면 범용 기능으로만 추가한다.
- 기존 파일을 임의로 삭제하거나 덮어쓰지 않는다. 같은 에피소드 안에서 생성 도구가 다시 만드는 파일은 예외다.
- 사용자 승인 없이 어떤 플랫폼(유튜브·인스타그램 등)에도 업로드하지 않는다. 7단계의 GitHub push는 사용자가 승인한 예외다.
- API 키는 환경변수로만 다루고 파일에 쓰지 않는다.
- 실행하거나 검증하지 못한 것을 완료라고 보고하지 않는다.
