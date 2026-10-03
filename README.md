# project-memory-scaffold

Claude Code 프로젝트에 파일 기반 장기 기억 운영 구조를 만드는 skill 이다.
CLAUDE.md 운영 규칙, `memory/` (STATE·HANDOFF·decisions·knowledge), memory-curator sub-agent, `migration/` 인수 흐름, 분량 상한 검사를 한 번에 놓는다.
WSoC_FPGA 프로젝트 (2026-09 ~ 10) 에서 쓰며 다듬은 구조를 다른 프로젝트에도 쓸 수 있게 일반화했다.

| 경로 | 내용 |
|---|---|
| `SKILL.md` | 적용 절차 — A 새 프로젝트, B 작업이 있는 폴더, C 갱신 |
| `REFERENCE.md` | 구조 설명서 — 폴더·파일의 역할, 규칙마다 왜 |
| `templates/` | 프로젝트에 복사해 채울 파일 (`CLAUDE.md.tmpl` 등 셋은 이름이 다르다 — SKILL.md "Template Map") |
| `VERSION`, `CHANGELOG.md` | 판 번호, 판마다 바뀐 템플릿 문장 (C 갱신의 근거) |
| `snippets/` | 사용자 선호 — 전역 `~/.claude/CLAUDE.md` 용 (영어 원문), 프로젝트 CLAUDE.md 절 용 (한국어) |

## Install on macOS

```bash
git clone <원격 저장소 URL> ~/.claude/skills/project-memory-scaffold
```

- 원격 저장소가 없으면 Windows PC 에서 `git bundle create project-memory-scaffold.bundle --all` 로 묶어 Mac 으로 옮긴 뒤 `git clone <bundle 경로> ~/.claude/skills/project-memory-scaffold` 로 받는다.
- 새 Claude Code session 에서 `/project-memory-scaffold` 가 보이면 설치된 것이다.
- 전역 선호 (한국어로 답하기, 바꾸기 전 설명·승인, 작업 폴더 밖 금지) 옮기기: `REFERENCE.md` "17. User Preferences".

설치하지 않고 쓰기: 이 폴더를 아무 곳에나 두고, 대상 프로젝트에서 Claude Code 에 이렇게 말한다.

```text
<이 폴더 경로>/SKILL.md 절차대로 이 폴더에 적용해 줘.
```

## Use

대상 프로젝트 폴더에서 Claude Code 를 열고:

```text
/project-memory-scaffold
```

skill 은 먼저 폴더를 살펴 경우를 가리고, 질문 → 계획 → 승인을 거친 뒤에만 파일을 쓴다.

| 경우 | 언제 | 하는 일 |
|---|---|---|
| A | 빈 폴더, 새 프로젝트 | 템플릿을 채워 만든다 |
| B | 작업은 있는데 이 구조가 없다 | 아무것도 덮어쓰지 않는다. 옛 CLAUDE.md 와 이전 기록은 `migration/incoming/<source-id>/` 로 옮겨 승격 흐름을 타게 하고 (옛 CLAUDE.md 는 `CLAUDE.md.orig`), 코드와 사람 문서는 제자리에 둔다. 적용 전에 커밋이나 백업을 권한다 — skill 이 먼저 묻는다 |
| C | 예전에 이 skill 로 만든 폴더 (CLAUDE.md 끝 `<!-- project-memory-scaffold vN -->`) | migration 으로 보내지 않는다. 새 판에서 바뀐 템플릿 문장만 diff 로 보이고 승인한 것만 고친다. 프로젝트 고유 내용은 건드리지 않는다 |

적용한 뒤에는 **대상 폴더에서 새 session 을 연다** (`cd <프로젝트>` 뒤 `claude`) — 새 CLAUDE.md 와 curator 는 session 을 시작할 때 작업 폴더에서 불러온다. 첫 문장 예는 SKILL.md "Step 6".

## Update the Skill

템플릿 문장이 바뀌면 판을 올린다. SKILL.md·REFERENCE.md·README.md 만 바뀌면 프로젝트 파일이 달라지지 않으므로 판을 올리지 않아도 된다.

1. `templates/` 를 고친다.
2. `CHANGELOG.md` 에 `## vN — YYYY-MM-DD` 절과 항목을 쓴다 (형식은 그 파일 머리). `old` 에는 이전 판 템플릿의 문장을 그대로 적는다 — 갱신 모드가 프로젝트에서 그 문장을 찾는다.
3. `VERSION` 을 N 으로 바꾼다.
4. 시험: 이전 판으로 만든 scratch 프로젝트에 C 를 돌려 그 항목만 제안되는지 본다.
5. 파일을 지정해 커밋하고 `git tag vN`, push 한다 (`git push origin main vN`).
6. Mac 에서 `git -C ~/.claude/skills/project-memory-scaffold pull --tags` 로 받고, 각 프로젝트에서 `/project-memory-scaffold` 로 C 를 돌린다.

## Tested

v1 (2026-10-04, Windows 11 · Git Bash · git 2.55 · Python 3.13, scratch 폴더). 시험마다 이 저장소를 처음 보는 agent 가 SKILL.md 만 읽고 따라갔다 (사용자 답과 승인은 미리 줌). 나온 문제를 고치고 A·B 는 세 번 돌렸다.

- A — 빈 git 저장소: 파일 17 개, `check_memory_size` OK, 남은 `{{…}}` 없음, 표식 v1, 커밋 1 개.
- B — 옛 CLAUDE.md, notes·TODO, 코드, `.cursorrules`, 하위 `src/CLAUDE.md`, git 이 추적하지 않는 메모, `work/` 를 무시하는 `.gitignore` 가 있는 저장소: 이전 기록만 `migration/incoming/<source-id>/` 로 옮겼다 (CLAUDE.md → `.orig`, rename 100%, 미추적 메모는 sha256 같음). 코드·사람 문서는 제자리 (내용 그대로), 지운 줄 0. 안전 규칙 1 개를 바로 옮기고 커밋 2 개 (옮기기 → 적용).
- C — A 에 같은 판으로 다시: 변경 없음, migration 으로 보낸 것 없음. 모의 v2 (항목 3 개) 로: 찾은 2 개만 diff 로 고치고 표식 v2, 프로젝트가 고쳐 둔 문장 1 개는 나란히 보이고 건너뜀, 프로젝트 고유 내용 그대로.
- macOS 에서는 아직 돌리지 않았다.
