# project-memory-scaffold

Claude Code 프로젝트에 파일 기반 장기 기억을 놓는 skill 이다. session 이 끝나도 다음 session 이 이어받고, 여러 session 이 동시에 일해도 기억이 꼬이지 않게 한다.

## In Computer Terms

한 프로젝트에서 session 여러 개가 일하는 모습은 코어 여러 개가 메모리를 함께 쓰는 것과 같다. 이름도 거기서 가져왔다.

| 이름 | 이 구조에서 | 컴퓨터로 치면 |
|---|---|---|
| `core` | session 하나 | CPU 코어 |
| `buffer` | session 마다 쓰는 쪽지 — `memory/buffer/<작업>.md` | 메모리에 쓰기 전에 담아 두는 곳 |
| `shared memory` | 공용 기억 — STATE, HANDOFF, decisions, knowledge | 여러 코어가 함께 쓰는 메모리 |
| `curator` | 공용 기억에 쓰는 유일한 agent | 메모리 컨트롤러 |
| `index` | 목차 — `memory/INDEX.md` | 찾아보기 |
| `fast save` | 작업이 끝날 때 하는 짧은 저장 | 작업하던 것을 저장 |
| `deep save` | 뒤에서 하는 꼼꼼한 정리 | 디스크 조각 모음 |
| `stale` | 맨 위 결론이 지금과 다를 수 있다는 표시 | 낡은 데이터 |

```text
읽기   모든 session  <--  shared memory
쓰기   session A  -->  buffer/slides.md  --+
       session B  -->  buffer/survey.md  --+-- fast save -->  curator (한 번에 하나)  -->  shared memory
정리   stale 문서  -- deep save (뒤에서) -->  지금 사실에 맞게 고쳐 쓴 문서
```

규칙은 하나다. **읽기는 누구나, 공용 기억에 쓰기는 한 번에 한 명만.** session 은 자기 쪽지에만 쓴다.

컴퓨터와 다른 점이 셋 있다.

- 쪽지는 파일이라 session 이 끊겨도 남는다. 새 session 이 읽고 이어간다.
- 저장할 때 쪽지를 다른 문서에 옮겨 적지 않는다. 원문 그대로 보관하고 목차에 위치만 적는다. 합치는 일은 deep save 가 한다.
- 다른 session 이 바꾼 내용이 내 session 에 저절로 들어오지 않는다. 필요할 때 다시 읽는다.

## When to Open Another Session

| 상황 | 방법 |
|---|---|
| 같은 프로젝트, 서로 다른 파일 | 같은 폴더에서 session 을 하나 더 연다 |
| 같은 프로젝트, 같은 파일을 둘이 고침 | git worktree 로 폴더 사본을 나눈다 |
| 목표와 마감이 아예 다름 | 새 폴더에 이 scaffold 를 새로 놓는다 |

PPT 나 그림처럼 자동으로 합칠 수 없는 파일은 언제나 한 session 만 고친다. session 이 하나여도 같은 방식으로 일한다 — 정리를 기다리는 시간이 줄어드는 것은 그때도 같다.

## In This Repository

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
| C | 예전에 이 skill 로 만든 폴더 (CLAUDE.md 끝 `<!-- project-memory-scaffold vN -->`) | migration 으로 보내지 않는다. 새 판에서 바뀐 것만 보이고 승인한 것만 고친다. 프로젝트 고유 내용은 묻고 나서만 옮긴다 (v1 → v2 에서는 목차를 만들 때) |

적용한 뒤에는 **대상 폴더에서 새 session 을 연다** (`cd <프로젝트>` 뒤 `claude`) — 새 CLAUDE.md 와 curator 는 session 을 시작할 때 작업 폴더에서 불러온다. 갱신했으면 전에 열어 둔 session 은 모두 닫는다. 첫 문장 예는 SKILL.md "Step 6".

일할 때는 따로 외울 것이 없다. session 이 CLAUDE.md 의 규칙대로 쪽지를 만들고, 끝나면 저장한다. 말로 시키려면:

```text
이 작업 fast save 해 줘.
지금 stale 이 뭐가 있는지 보고, deep save 할 것이 있으면 돌려 줘.
```

## Update the Skill

템플릿 문장이 바뀌면 판을 올린다. SKILL.md·REFERENCE.md·README.md 만 바뀌면 프로젝트 파일이 달라지지 않으므로 판을 올리지 않아도 된다.

1. `templates/` 를 고친다.
2. `CHANGELOG.md` 에 `## vN — YYYY-MM-DD` 절과 항목을 쓴다 (형식은 그 파일 머리). `old` 에는 이전 판 템플릿의 문장을 그대로 적는다 — 갱신 모드가 프로젝트에서 그 문장을 찾는다.
3. `VERSION` 을 N 으로 바꾼다.
4. 시험: 이전 판으로 만든 scratch 프로젝트에 C 를 돌려 그 항목만 제안되는지 본다.
5. 파일을 지정해 커밋하고 `git tag vN`, push 한다 (`git push origin main vN`).
6. Mac 에서 `git -C ~/.claude/skills/project-memory-scaffold pull --tags` 로 받고, 각 프로젝트에서 `/project-memory-scaffold` 로 C 를 돌린다.

## Tested

v2 (2026-12-30, Windows 11 · Git Bash · git 2.55 · Python 3.11·3.13). 실제 프로젝트의 사본과 scratch 폴더에서 시험했다. 원본은 읽기만 했다.

- **지금 방식과 비교** — 문서 57 개가 쌓인 프로젝트에서 같은 정리 두 번을 v1 과 v2 의 방식으로 했다. 기다린 시간 21.1 분 → 10.5 분, 그때 쓴 토큰 약 74 만 → 27 만. 처음 보는 agent 가 memory 만 읽고 푼 문제는 v1, v2 (deep save 전), v2 (deep save 뒤) 모두 22 개 가운데 22 개. 대신 뒤에서 도는 deep save 가 문서 다섯과 시작 파일 둘에 모두 48 분·약 170 만 토큰을 썼다. 한 프로젝트에서 한 번씩 잰 값이다.
- **동시 저장** — curator 둘이 같은 폴더에서 동시에 fast save 했다. 먼저 끝난 쪽의 변경을 나중 쪽이 알아채고 이어 썼고, 잃은 것이 없다. 공용 파일은 잠근 동안에만 바뀌었고, 잠근 시간은 한 번에 0.3 초가 안 된다. 스크립트로는 여덟이 한꺼번에 잠가 보았다.
- **A** — README 만 있는 git 저장소: 새 파일 20 개, `RESULT: OK`.
- **C (v1 → v2)** — 문서 58 개에 프로젝트가 고친 곳이 많은 사본과, 작은 프로젝트에 각각. 24 항목을 모두 넣었고, 안전 규칙과 프로젝트가 더한 행은 그대로다. 큰 사본에서는 항목의 절반 넘게 프로젝트에 맞춰야 했다.
- **변경 목록** — v1 템플릿에 CHANGELOG 의 v2 항목을 모두 적용하면 v2 템플릿과 글자까지 같다.
- 아직 해 보지 않은 것: B 를 v2 로 돌리기 (절차는 v1 과 같다), macOS, git worktree 로 나눈 뒤 합쳐서 저장하기, 60k 자에 가까운 문서의 deep save, 실제 일에서 며칠 써 보기.

v1 (2026-10-04, Windows 11 · Git Bash · git 2.55 · Python 3.13, scratch 폴더). 시험마다 이 저장소를 처음 보는 agent 가 SKILL.md 만 읽고 따라갔다 (사용자 답과 승인은 미리 줌). 나온 문제를 고치고 A·B 는 세 번 돌렸다.

- A — 빈 git 저장소: 파일 17 개, `check_memory_size` OK, 남은 `{{…}}` 없음, 표식 v1, 커밋 1 개.
- B — 옛 CLAUDE.md, notes·TODO, 코드, `.cursorrules`, 하위 `src/CLAUDE.md`, git 이 추적하지 않는 메모, `work/` 를 무시하는 `.gitignore` 가 있는 저장소: 이전 기록만 `migration/incoming/<source-id>/` 로 옮겼다 (CLAUDE.md → `.orig`, rename 100%, 미추적 메모는 sha256 같음). 코드·사람 문서는 제자리 (내용 그대로), 지운 줄 0. 안전 규칙 1 개를 바로 옮기고 커밋 2 개 (옮기기 → 적용).
- C — A 에 같은 판으로 다시: 변경 없음, migration 으로 보낸 것 없음. 모의 v2 (항목 3 개) 로: 찾은 2 개만 diff 로 고치고 표식 v2, 프로젝트가 고쳐 둔 문장 1 개는 나란히 보이고 건너뜀, 프로젝트 고유 내용 그대로.
- macOS 에서는 아직 돌리지 않았다.
