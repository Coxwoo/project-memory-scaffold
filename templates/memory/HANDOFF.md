# HANDOFF

> session 교체용 인수인계서이자 시작 진입점. 120 줄·9,000 자 이하 (`{{PYTHON_CMD}} scripts/check_memory_size.py`).
> 상태·할 일·미결은 `memory/STATE.yaml` 에 있다 — 여기서 반복하지 않는다. 지난 일은 git 과 `{{RESULTS_DOC}}`.

- Last updated: {{DATE}} — {{LAST_UPDATED_NOTE}}
- Updated by: main-agent

## Start Procedure

1. 이 파일을 읽는다.
2. `memory/STATE.yaml` 을 읽는다. 시작 때 읽는 것은 여기까지다.
3. 일을 시작할 때 아래 "Where to Read" 에서 그 일의 문서만 읽는다.
4. `git status`, `git log -3` 으로 이 파일·STATE 가 repo 와 맞는지 본다. 다르면 구현을 믿고 memory 를 고친다.

## First Things

{{FIRST_THINGS}}

## Now

{{NOW}}

## Next Work

{{NEXT_WORK}}

## Where to Read

| 작업 | 읽을 곳 |
|---|---|
{{WHERE_TO_READ_ROWS}}
| legacy 자료 | `migration/README.md`, `migration/STATUS.yaml` |
| 결정 | `memory/decisions/` (파일명이 주제) |
| 지식 전체 목록 | `memory/knowledge/README.md` |
| memory 갱신 | CLAUDE.md "Memory"·"Checkpoints", `.claude/agents/memory-curator.md`, `scripts/check_memory_size.py` |

## Recent Decisions

- 없음 (최근 두 session 치만 한 줄씩, DEC 번호와 함께. 사용자 결정은 원문 인용 그대로)

## Git

- 커밋은 사용자 확인 뒤, 파일을 지정해서 한다 — `git add -A`·`git add .` 를 쓰지 않는다 (CLAUDE.md "Safety Rules").
- 이 파일을 쓸 때의 HEAD: {{LAST_COMMIT}}
- 커밋 대기: {{PENDING_COMMIT}}
