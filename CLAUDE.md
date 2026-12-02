# 교과서 너머 (Beyond the Classroom) — 픽셀아트 교육 쇼츠 스튜디오

주제 하나로 50초 세로 쇼츠를 만든다. 실행 명령: `/make-short [주제]` (`.claude/skills/make-short/SKILL.md`)

## 구조
```
brand/STYLE_GUIDE.md        브랜드 규격 (스펙·구조·팔레트·레이아웃·사운드)
.claude/agents/             researcher, writer, pixel-artist, sound-director, animator, reviewer
src/                        Remotion 영상 엔진. 공통 템플릿이며 에피소드 데이터만 읽는다
tools/                      파이프라인(Python)
  common.py                 고정 규격, 경로, 번들 ffmpeg
  pixel.py                  팔레트, ASCII 스프라이트, 주인공 누리
  chiptune.py               BGM·효과음 합성
  make_brand.py             public/brand 생성(누리, 아이콘, 폰트, 오디오)
  tts.py                    대사별 나레이션 생성 + 실측
  timeline.py               대본 + 음성 + 연출 → timeline.json, subtitles.srt
  qa.py                     렌더 결과 기술 검수
  produce.py                tts → timeline → render → qa
public/brand/               공통 에셋
public/episodes/<slug>/     에피소드 데이터와 산출물 전부
renders/<slug>.mp4          완성 영상
```

## 에피소드 폴더 (`public/episodes/<slug>/`)
research.md → script.json, storyboard.md → art.py, assets/ → audio/ → scenes.json → timeline.json, subtitles.srt → qa/ → review.md, youtube.md

## 명령
- `python tools/produce.py <slug> [--from tts|timeline|render|qa]`
- `python tools/timeline.py --selftest`
- `npm run typecheck`
- `npm run studio`: 미리보기. Props에 timeline.json 내용을 넣는다.

## 규칙
- 엔진과 에피소드 데이터를 분리한다. 새 주제 때문에 `src/`를 고치지 않는다.
- 기존 파일을 임의로 삭제하거나 덮어쓰지 않는다. 사용자 승인 없이 업로드하지 않는다. API 키는 환경변수로만 쓴다.
- ffmpeg는 PATH가 아닌 Remotion 번들(`node_modules/@remotion/compositor-win32-x64-msvc/`)을 쓴다.
- 이 폴더는 홈 디렉터리 git 저장소 안에 있다. 커밋하지 않는다.
