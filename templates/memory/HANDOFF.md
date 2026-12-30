# HANDOFF

> session 교체용 인수인계서이자 시작 진입점. 120 줄·9,000 자 이하 (`{{PYTHON_CMD}} scripts/check_memory_size.py`).
> 상태·할 일·미결은 `memory/STATE.yaml`, session 마다 하는 일은 `memory/buffer/` 에 있다 — 여기서 반복하지 않는다. 지난 일은 git 과 `{{RESULTS_DOC}}`.

- Last updated: {{DATE}} — {{LAST_UPDATED_NOTE}}
- Updated by: main-agent

## Start Procedure

1. 이 파일을 읽는다.
2. `memory/STATE.yaml` 을 읽는다.
3. `memory/buffer/` 에 쪽지가 있으면 본다 — 하다 만 일이거나 다른 session 이 하는 일이다. 시작 때 읽는 것은 여기까지다.
4. 일을 시작할 때 `memory/INDEX.md` 에서 그 일의 문서만 골라 읽는다. memory 밖의 문서는 아래 "Where to Read".
5. `git status`, `git log -3` 으로 이 파일·STATE 가 repo 와 맞는지 본다. 다르면 구현을 믿고, 고칠 것을 쪽지에 적는다.

## First Things

{{FIRST_THINGS}}

## Now

{{NOW}}

## Next Work

{{NEXT_WORK}}

## Where to Read

memory 문서는 `memory/INDEX.md` 에서 찾는다. 여기에는 memory 밖의 문서와, 콕 집어 볼 절만 적는다.

| 작업 | 읽을 곳 |
|---|---|
{{WHERE_TO_READ_ROWS}}
| legacy 자료 | `migration/README.md`, `migration/STATUS.yaml` |
| memory 저장 | CLAUDE.md "Saves", `memory/buffer/TEMPLATE.md`, `.claude/agents/memory-curator.md` |

## Recent Decisions

- 없음 (최근 두 session 치만 한 줄씩, DEC 번호와 함께. 사용자 결정은 원문 인용 그대로)

## Git

- 커밋은 사용자 확인 뒤, 파일을 지정해서 한다 — `git add -A`·`git add .` 를 쓰지 않는다 (CLAUDE.md "Safety Rules").
- 이 파일을 쓸 때의 HEAD: {{LAST_COMMIT}}
- 커밋 대기: {{PENDING_COMMIT}}
