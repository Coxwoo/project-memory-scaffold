# CHANGELOG

판마다 템플릿 (`templates/`) 에서 바뀐 문장을 적는다. 갱신 모드 (SKILL.md "Update Mode (C)") 는 프로젝트의 표식 `project-memory-scaffold vN` 보다 새 판의 항목만 읽어, 프로젝트 파일에서 `old` 를 찾아 diff 로 제안한다.
판 번호는 템플릿이 바뀔 때만 올린다. SKILL.md·REFERENCE.md·README.md 만 바뀌면 프로젝트 파일이 달라지지 않으므로 올리지 않는다.

## Entry Format

```text
## vN — YYYY-MM-DD

### vN-K — <한 줄 요약>
- file: <프로젝트 쪽 경로 — 예: .claude/agents/memory-curator.md, CLAUDE.md>
- section: <절 제목>
- change: add | replace | remove | new-file | replace-file
- old: |     (replace·remove) 이전 판 템플릿의 문장 그대로. {{…}} 는 그대로 두면 갱신 모드가 프로젝트에서 채운 값과 맞춰 본다
    <text>
- after: |   (add) 이 문장 바로 뒤에 넣는다. 없으면 절 끝
    <text>
- new: |     (add·replace) 새 판의 문장 그대로
    <text>
- template: <templates/ 의 파일>   (new-file·replace-file) 이 파일을 채워 만든다. 문장을 여기 옮기지 않는다
- keep: <프로젝트 것을 남길 값>    (replace-file, 있으면)
- how: |     (있으면) 프로젝트 내용을 옮기는 순서
    <text>
- why: <바꾼 이유>
- project_content: no   (yes 면 프로젝트 고유 내용에 닿는다 — 갱신 모드가 늘 나란히 보이고 묻는다)
```

## v2 — 2026-12-30

한 프로젝트에서 session 여러 개가 동시에 일할 수 있게 하고, 정리하느라 기다리는 시간을 줄였다. 쪽지 (`buffer/`), 목차 (`INDEX.md`), fast save·deep save 가 새로 생겼다. 까닭과 측정값은 `REFERENCE.md` 8·19 절.

**준비** — 두 파일의 원문을 복사해 둔다 (옮기지 않는다. 뒤의 항목들이 제자리의 파일을 고친다). 계획 표에도 한 줄로 넣는다.

- `memory/HANDOFF.md` 를 `memory/archive/HANDOFF.<YYYY-MM-DD>.md` 로
- `memory/knowledge/README.md` 를 `memory/archive/knowledge-README.<YYYY-MM-DD>.md` 로

그다음 순서대로 적용한다. v2-1 – v2-4 의 새 파일이 있어야 뒤의 규칙이 가리키는 곳이 생긴다. 모두 적용하는 것을 권한다 — 서로 물려 있어 일부만 넣으면 규칙이 없는 파일을 가리킨다.

### v2-1 — 공용 기억을 한 번에 하나씩 쓰게 하는 잠금 스크립트

- file: scripts/memory_lock.py
- section: (파일 전체)
- change: new-file
- template: templates/scripts/memory_lock.py
- keep: 실행 명령 표기 (Windows 와 Mac 의 명령을 함께 적은 것 등)
- why: 두 session 이 같은 때에 저장하면 한쪽 내용이 사라질 수 있다.
- project_content: no

### v2-2 — 검사 스크립트: 쪽지·목차·DEC 번호·deep save 때를 함께 본다

- file: scripts/check_memory_size.py
- section: (파일 전체)
- change: replace-file
- template: templates/scripts/check_memory_size.py
- keep: `CAPS` 의 HANDOFF·STATE 값, `TOKENS_PER_CHAR`, `RUN_CMD` 와 실행 명령 표기 (프로젝트가 바꿨으면). CLAUDE.md 상한은 v2-5 와 같이 정한다
- why: v1 은 글자 수만 봤다. 병렬로 일한 두 갈래를 합쳐 DEC 번호가 겹쳐도 OK 를 냈다.
- project_content: no

### v2-3 — session 마다 쓰는 쪽지의 틀

- file: memory/buffer/TEMPLATE.md
- section: (파일 전체)
- change: new-file
- template: templates/memory/buffer/TEMPLATE.md
- why: session 이 저마다 자기 파일에만 쓰면 부딪칠 일이 없다. 쪽지는 그대로 보관되므로 여기에 이유와 근거가 있어야 한다.
- project_content: no

### v2-4 — 목차

- file: memory/INDEX.md
- section: (파일 전체)
- change: new-file
- template: templates/memory/INDEX.md
- how: |
    1. `decisions/`·`knowledge/` 의 문서마다 (README.md·TEMPLATE.md 는 빼고) 행을 하나씩 만든다. "이럴 때 읽는다" 는 문서 제목, `knowledge/README.md` 의 옛 Index, HANDOFF "Where to Read" 를 보고 한 줄로 새로 쓴다. 옛 Index 의 문장을 그대로 옮기지 않는다.
    2. 상태는 `최신` 으로 시작한다. 뒤집힌 DEC 는 `superseded by DEC-NNN`. 제목·Status 줄·STATE·HANDOFF 만 보고도 낡은 것이 드러나는 문서는 `stale YYYY-MM-DD — <까닭>` 으로 한다. 이것을 찾으려고 문서를 모두 읽지 않는다. 길다는 이유로 `stale` 을 붙이지 않는다.
    3. 이미 커진 문서를 한꺼번에 고쳐 쓰지 않는다. 비용이 크다. 새 내용이 쌓이는 문서부터 deep save 가 하나씩 한다.
- why: 어느 문서를 열지, 그 문서를 믿어도 되는지를 한 곳에서 본다. v1 의 목록은 knowledge 에만 있었고, 내용 요약이 쌓여 한 줄이 2,000 자 가까이 된 프로젝트도 있었다.
- project_content: yes

### v2-5 — CLAUDE.md 상한

- file: CLAUDE.md
- section: (머리)
- change: replace
- old: |
    이 파일은 프로젝트를 운영하기 위한 지속적인 규칙만 담는다 (110 줄·5,000 자 이하).
- new: |
    이 파일은 프로젝트를 운영하기 위한 지속적인 규칙만 담는다 (130 줄·6,000 자 이하).
- why: 저장 규칙이 늘어난 만큼 올렸다 (110 줄·5,000 자 → 130 줄·6,000 자). 프로젝트가 정한 상한이 따로 있으면 그것을 따른다.
- project_content: no

### v2-6 — 시작 절차: 쪽지와 목차

- file: CLAUDE.md
- section: Session Start
- change: replace
- old: |
    ## Session Start

    시작 때 읽는 것은 `memory/HANDOFF.md` 와 `memory/STATE.yaml` 둘뿐이다.

    1. `memory/HANDOFF.md` 를 읽는다 — 먼저 할 것, 지금, 다음 작업, 작업별로 읽을 곳.
    2. `memory/STATE.yaml` 을 읽는다 — 단계, 할 일, 사용자 답 대기, 미결.
    3. 다른 문서 (계획서, decisions, knowledge, migration) 는 HANDOFF 의 "Where to Read" 가 가리키는 것만, 그 작업을 할 때 읽는다.
    4. `git status` 와 `git log -3` 으로 HANDOFF·STATE 가 repo 와 맞는지 본다. 다르면 구현을 믿고 memory 를 고친다.
- new: |
    ## Session Start

    시작 때 읽는 것은 `memory/HANDOFF.md`, `memory/STATE.yaml`, 그리고 `memory/buffer/` 에 남은 쪽지뿐이다.

    1. `memory/HANDOFF.md` 를 읽는다 — 먼저 할 것, 지금, 다음 작업.
    2. `memory/STATE.yaml` 을 읽는다 — 단계, 할 일, 사용자 답 대기, 미결.
    3. `memory/buffer/` 에 쪽지가 있으면 본다. 하다 만 일이면 이어가고, 다른 session 이 하는 일이면 그 쪽지의 "고치는 파일" 을 건드리지 않는다.
    4. 다른 문서는 `memory/INDEX.md` 에서 고른 것만, 그 작업을 할 때 읽는다. 상태가 `stale` 이면 맨 위 결론이 지금과 다를 수 있다 — 거기 적힌 `memory/saved/` 의 항목을 함께 읽는다 (그쪽이 더 새 내용이다).
    5. `git status` 와 `git log -3` 으로 HANDOFF·STATE 가 repo 와 맞는지 본다. 다르면 구현을 믿고, 고칠 것을 쪽지에 적는다. 모르는 변경은 먼저 buffer 에서 누구의 작업인지 본다.
- why: 하다 만 일과 다른 session 의 일을 먼저 알아야 겹치지 않는다. stale 문서는 쪽지와 함께 읽어야 맞는 답이 나온다.
- project_content: no

### v2-7 — 역할: 공용 기억에는 curator 만 쓴다

- file: CLAUDE.md
- section: Roles
- change: replace
- old: |
    | 분석, 계획, 구현, 디버깅, 기술적 판단과 결정 | Main Agent |
    | 상태 정리, 결정 기록, 지식 정리, HANDOFF 작성, memory-구현 불일치 확인 | memory-curator (`.claude/agents/memory-curator.md`) |
- new: |
    | 분석, 계획, 구현, 디버깅, 기술적 판단과 결정, 자기 쪽지 (buffer) 쓰기 | Main Agent |
    | 공용 기억에 쓰기 (fast save·deep save), memory-구현 불일치 확인, legacy 검토 | memory-curator (`.claude/agents/memory-curator.md`) |
- why: 쓰는 이가 하나여야 꼬이지 않는다.
- project_content: no

### v2-8 — memory 표

- file: CLAUDE.md
- section: Memory
- change: replace
- old: |
    | `memory/STATE.yaml` | 현재 상태만: 단계, 할 일, 사용자 답 대기, 진짜 미결 (한 줄씩, 상세 위치를 가리킨다). **80 줄·6,500 자 이하.** 이력·규칙·파라미터·파일 목록을 두지 않는다. |
    | `memory/HANDOFF.md` | session 교체용 인수인계서이자 시작 진입점. 바로 이어가는 데 필요한 정보와 작업별로 읽을 곳만. **120 줄·9,000 자 이하.** STATE 의 내용을 반복하지 않는다. |
    | `memory/decisions/` | 중요한 의사결정 기록. `DEC-NNN-short-slug.md`, template 은 `TEMPLATE.md`. |
    | `memory/knowledge/` | 장기 지식과 주제별 규칙·함정. 목록과 기준은 `memory/knowledge/README.md`. |
- new: |
    | `memory/STATE.yaml` | 현재 상태만: 단계, 할 일, 사용자 답 대기, 진짜 미결 (한 줄씩, 상세 위치를 가리킨다). **80 줄·6,500 자 이하.** 이력·규칙·파라미터·파일 목록을 두지 않는다. |
    | `memory/HANDOFF.md` | session 교체용 인수인계서이자 시작 진입점. 바로 이어가는 데 필요한 정보만. **120 줄·9,000 자 이하.** STATE 의 내용을 반복하지 않는다. |
    | `memory/INDEX.md` | 목차. 문서마다 "이럴 때 읽는다" 한 줄과 상태 (`최신`·`stale`). |
    | `memory/decisions/` | 중요한 의사결정 기록. `DEC-NNN-short-slug.md`, template 은 `TEMPLATE.md`. |
    | `memory/knowledge/` | 장기 지식과 주제별 규칙·함정. 기준은 `memory/knowledge/README.md`. |
    | `memory/buffer/` | session 마다 쓰는 쪽지. 그 session 만 쓴다. 틀은 `TEMPLATE.md`. |
    | `memory/saved/` | 저장한 쪽지의 원문. 아직 본문에 합치지 않은 새 내용이다. |
    | `memory/archive/` | 고쳐 쓰기 전의 원문. 평소에는 읽지 않는다. |
- why: INDEX, buffer, saved, archive 가 생겼다.
- project_content: no

### v2-9 — Checkpoints → Saves

- file: CLAUDE.md
- section: Checkpoints
- change: replace
- old: |
    ## Checkpoints

    작은 수정이나 사소한 파일 변경마다 갱신하지 않는다. 다음 checkpoint 에서 memory-curator 를 호출한다.

    - 중요한 설계 결정이 내려졌을 때
    - 프로젝트 phase 가 바뀌었을 때
    - 중요한 기능이 완료되었을 때
    - 중요한 실패 원인이나 해결 방법을 발견했을 때
    - 여러 작업을 진행한 뒤 현재 상태를 정리할 필요가 있을 때
    - session 을 종료하거나 Main Agent 를 교체하기 전 (HANDOFF 갱신 필수)

    memory-curator 를 호출할 때 Main Agent 는 무슨 일이 있었는지를 명시적으로 전달한다: 결정 내용과 이유, 완료·변경된 것, 발견한 사실, 실패한 접근. curator 는 전달받지 않은 이유를 지어내지 않는다.

    checkpoint 를 마치면 `{{PYTHON_CMD}} scripts/check_memory_size.py` 로 상한을 확인한다.
- new: |
    ## Saves

    공용 기억 (위 표에서 buffer 를 뺀 것) 에는 memory-curator 만, 한 번에 하나씩 쓴다. session 은 자기 쪽지에만 쓴다. session 이 하나여도 같다.
    쪽지 쓰기와 두 저장은 `memory/` 만 고친다. 사용자가 이 규칙을 놓을 때 승인한 일이므로 매번 묻지 않는다.

    1. **시작** — `memory/buffer/TEMPLATE.md` 를 복사해 쪽지를 만들고, 끝나는 기준과 고치는 파일을 먼저 적는다. 남길 것이 없는 짧은 일에는 만들지 않는다.
    2. **작업** — 결정과 이유, 근거, 발견한 사실, 안 된 시도를 쪽지에 적는다. curator 는 대화를 보지 못하므로 쪽지에 없는 것은 남지 않는다.
    3. **fast save** — 끝나는 기준을 채웠을 때, 또는 다른 session 이 그 결과를 쓸 때. memory-curator 에게 `fast save: memory/buffer/<작업>.md` 를 맡긴다.
    4. **deep save** — 검사가 `DEEP SAVE DUE` 를 찍었을 때 찍힌 것만, STATE 의 `phase` 를 바꿀 때는 쪽지가 달린 stale 문서 모두. 뒤에서 (background) `deep save: <찍힌 것>` 을 맡기고 한 줄로 알린다.

    덜 끝난 채 session 을 닫을 때는 저장하지 않는다. 쪽지를 지금 상태로 고쳐 두면 다음 session 이 이어간다.
    context 가 압축된 뒤에는 자기 쪽지부터 다시 읽고 이어간다. 대화의 자세한 내용은 요약에서 빠졌을 수 있다.
    한 파일은 한 session 만 고친다 — PPT·그림처럼 자동으로 합칠 수 없는 파일은 특히.
    git worktree 에서는 쪽지만 쓰고 함께 커밋한다. 합친 뒤 본 폴더에서 저장한다.
    검사는 `{{PYTHON_CMD}} scripts/check_memory_size.py`. fast save 가 끝날 때마다 curator 가 돌린다.
- why: 저장하는 때를 셀 수 있는 규칙으로 바꿨다. 기다리는 저장 (fast save) 과 뒤에서 하는 저장 (deep save) 을 나눴다.
- project_content: no

### v2-10 — 폴더 표의 scripts 행

- file: CLAUDE.md
- section: Folders
- change: replace
- old: |
    | `scripts/` | 도구 스크립트 — `check_memory_size.py` (memory 분량 상한 검사) |
- new: |
    | `scripts/` | 도구 스크립트 — `check_memory_size.py` (memory 검사), `memory_lock.py` (저장을 한 번에 하나로) |
- why: 잠금 스크립트가 생겼다.
- project_content: no

### v2-11 — curator: fast save 와 deep save

- file: .claude/agents/memory-curator.md
- section: (파일 전체)
- change: replace-file
- template: templates/.claude/agents/memory-curator.md
- keep: frontmatter 의 `model`·`effort`, 정본 목록에 프로젝트가 더한 것, "Do Not" 에 프로젝트가 더한 규칙, 실행 명령 표기
- why: 정리 한 번이 4–12 분 걸렸고 절반 넘게 읽고 대조하는 시간이었다. 기다리는 부분과 기다리지 않는 부분을 나눴다.
- project_content: no

### v2-12 — 쪽지가 있는 곳

- file: memory/HANDOFF.md
- section: (머리)
- change: replace
- old: |
    > 상태·할 일·미결은 `memory/STATE.yaml` 에 있다 — 여기서 반복하지 않는다. 지난 일은 git 과 `{{RESULTS_DOC}}`.
- new: |
    > 상태·할 일·미결은 `memory/STATE.yaml`, session 마다 하는 일은 `memory/buffer/` 에 있다 — 여기서 반복하지 않는다. 지난 일은 git 과 `{{RESULTS_DOC}}`.
- why: session 마다 하는 일은 HANDOFF 가 아니라 쪽지에 있다.
- project_content: no

### v2-13 — 시작 절차

- file: memory/HANDOFF.md
- section: Start Procedure
- change: replace
- old: |
    ## Start Procedure

    1. 이 파일을 읽는다.
    2. `memory/STATE.yaml` 을 읽는다. 시작 때 읽는 것은 여기까지다.
    3. 일을 시작할 때 아래 "Where to Read" 에서 그 일의 문서만 읽는다.
    4. `git status`, `git log -3` 으로 이 파일·STATE 가 repo 와 맞는지 본다. 다르면 구현을 믿고 memory 를 고친다.
- new: |
    ## Start Procedure

    1. 이 파일을 읽는다.
    2. `memory/STATE.yaml` 을 읽는다.
    3. `memory/buffer/` 에 쪽지가 있으면 본다 — 하다 만 일이거나 다른 session 이 하는 일이다. 시작 때 읽는 것은 여기까지다.
    4. 일을 시작할 때 `memory/INDEX.md` 에서 그 일의 문서만 골라 읽는다. memory 밖의 문서는 아래 "Where to Read".
    5. `git status`, `git log -3` 으로 이 파일·STATE 가 repo 와 맞는지 본다. 다르면 구현을 믿고, 고칠 것을 쪽지에 적는다.
- why: CLAUDE.md "Session Start" 와 같게.
- project_content: no

### v2-14 — Where to Read 머리말

- file: memory/HANDOFF.md
- section: Where to Read
- change: replace
- old: |
    ## Where to Read

    | 작업 | 읽을 곳 |
- new: |
    ## Where to Read

    memory 문서는 `memory/INDEX.md` 에서 찾는다. 여기에는 memory 밖의 문서와, 콕 집어 볼 절만 적는다.

    | 작업 | 읽을 곳 |
- how: |
    1. INDEX 에 있는 memory 문서만 가리키는 행은 뺀다.
    2. memory 밖의 문서가 섞인 행은 memory 문서 이름만 빼고 남긴다. 어느 절을 콕 집어 가리키는 위치 (문서와 절 제목) 는 남긴다 — INDEX 에는 절이 없다.
- why: 목차가 두 곳이면 따로 늙는다.
- project_content: yes

### v2-15 — Where to Read 의 memory 행

- file: memory/HANDOFF.md
- section: Where to Read
- change: replace
- old: |
    | legacy 자료 | `migration/README.md`, `migration/STATUS.yaml` |
    | 결정 | `memory/decisions/` (파일명이 주제) |
    | 지식 전체 목록 | `memory/knowledge/README.md` |
    | memory 갱신 | CLAUDE.md "Memory"·"Checkpoints", `.claude/agents/memory-curator.md`, `scripts/check_memory_size.py` |
- new: |
    | legacy 자료 | `migration/README.md`, `migration/STATUS.yaml` |
    | memory 저장 | CLAUDE.md "Saves", `memory/buffer/TEMPLATE.md`, `.claude/agents/memory-curator.md` |
- why: 결정과 지식 목록은 INDEX 에 있다.
- project_content: no

### v2-16 — STATE 머리말

- file: memory/STATE.yaml
- section: (머리)
- change: replace
- old: |
    # 미결은 한 줄씩 "무엇 — 상세 위치". 닫히면 지운다. 불확실하면 unverified / unknown 으로 적는다.
- new: |
    # session 마다 하는 일은 buffer/ 에 있다. 이 파일은 memory-curator 만 고친다 (CLAUDE.md "Saves").
    # 미결은 한 줄씩 "무엇 — 상세 위치". 닫히면 지운다. 불확실하면 unverified / unknown 으로 적는다.
- why: STATE 는 프로젝트 전체의 상태다. session 마다 하는 일은 쪽지에 있다.
- project_content: no

### v2-17 — active_task 의 뜻

- file: memory/STATE.yaml
- section: current_work
- change: replace
- old: |
      active_task: "{{ACTIVE_TASK}}"
- new: |
      active_task: "{{ACTIVE_TASK}}"   # 프로젝트의 지금 초점 하나. 동시에 도는 작업은 buffer/ 를 본다
- why: 동시에 도는 작업이 여럿일 수 있다. 값은 그대로 두고 뒤에 주석만 더한다.
- project_content: no

### v2-18 — Addendum 대신 합치기

- file: memory/decisions/TEMPLATE.md
- section: (주석 5)
- change: replace
- old: |
    5. 결정은 그대로이고 새 사실·확인·세부만 더해지면 새 record 를 만들지 않고 끝에 "## Addendum YYYY-MM-DD — <요지>" 절을 더한다. Addendum 에도 Decided by 와 근거를 적는다.
- new: |
    5. 결정은 그대로이고 새 사실·확인·세부만 더해지면 새 record 를 만들지 않는다. 새 내용은 쪽지로 저장되고 (memory/saved/), deep save 때 이 문서의 해당 절에 합친다. 뒤에 덧붙이기만 하지 않는다.
       합친 뒤에는 맨 위에 "## Current Conclusion" (다섯 줄 안팎) 과 절 목록을 두고, 뒤집힌 값은 "## Change History" 에 한 줄로 남긴다 (언제, 무엇에서 무엇으로, 왜).
- why: 덧붙이기만 하면 문서가 끝없이 자란다. 가장 큰 DEC 넷은 80–94 % 가 Addendum 이었고, 옛 값이 표시 없이 남아 읽는 이를 헷갈리게 했다.
- project_content: no

### v2-19 — 문서를 나누는 기준

- file: memory/knowledge/README.md
- section: File Rules
- change: replace
- old: |
    - 새 문서를 만들면 아래 "Index" 에 한 줄을 더한다.
- new: |
    - 새 문서를 만들면 `memory/INDEX.md` 의 "Knowledge" 에 한 줄을 더한다.
    - 같이 읽히는 내용은 한 문서에 두고, 따로 읽히는 내용만 나눈다. 8,000 자는 나눌지 살펴보라는 알람이다. 긴 표나 목록은 나누지 않는다 — 필요한 줄만 검색해서 읽는다.
- why: 크기보다 따로 읽히는가로 나눈다.
- project_content: no

### v2-20 — 문서 머리의 결론

- file: memory/knowledge/README.md
- section: Document Format
- change: replace
- old: |
    각 문서 상단에 메타 정보를 둔다.
- new: |
    각 문서 상단에 메타 정보와 `## Current Conclusion` (다섯 줄 안팎) 을 둔다. 문서가 길면 절 목록도 둔다 — 필요한 절만 읽을 수 있다.
- why: 문서를 다 읽지 않고 필요한 절만 읽게 한다.
- project_content: no

### v2-21 — 구현과 다를 때

- file: memory/knowledge/README.md
- section: Document Format
- change: replace
- old: |
    - 구현과 다른 내용을 발견하면 문서를 갱신하거나 Status 를 `outdated` 로 바꾼다.
- new: |
    - 구현과 다른 내용을 발견하면 쪽지에 적는다. 저장할 때 INDEX 에 `stale` 이 붙고, deep save 때 고친다.
- why: 공용 기억은 저장할 때만 고친다.
- project_content: no

### v2-22 — Index 를 INDEX.md 로

- file: memory/knowledge/README.md
- section: Index
- change: replace
- old: |
    ## Index

    | 파일 | 주제 |
    |---|---|
- new: |
    ## Index

    목차는 `memory/INDEX.md` 한 곳에 둔다.
- how: |
    1. 옛 행마다 숫자 (단위까지 — `3번`, `5초`)·날짜·백틱 안의 이름을 뽑아 그 행의 문서에 있는지 스크립트로 견준다. 숫자가 없는 말은 눈으로 견준다.
    2. 정말 문서에 없는 내용은 문서로 옮긴 뒤에 표 (행 전부) 를 뺀다. 표 말고 프로젝트가 더한 문장은 남긴다.
- why: 목차는 한 곳에 둔다.
- project_content: yes

### v2-23 — 찾기

- file: memory/knowledge/README.md
- section: Search
- change: replace
- old: |
    ## Search

    이 목록과 파일명, grep 으로 찾는다. 문서가 많아져 찾기 어려워지면 그때 semantic search 도입을 검토한다.
- new: |
    ## Search

    `memory/INDEX.md` 와 파일명, grep 으로 찾는다. 문서가 수백 개가 되어 목차로 찾기 어려워지면 그때 semantic search 도입을 검토한다.
- why: INDEX 를 가리킨다.
- project_content: no

### v2-24 — 잠금 파일을 git 에서 뺀다

- file: .gitignore
- section: Python
- change: replace
- old: |
    # Python (scripts/check_memory_size.py)
- new: |
    # 저장 잠금 (scripts/memory_lock.py) 과 쓰는 중인 새 본문 (deep save)
    memory/.save.lock
    memory/.draft-*

    # Python (scripts/)
- why: 둘 다 저장하는 동안에만 있는 파일이다. 주석 줄이 프로젝트마다 다르면 `memory/` 로 시작하는 두 줄만 더한다.
- project_content: no

## v1 — 2026-10-04

- 첫 판. WSoC_FPGA 프로젝트 (2026-09-22 ~ 10-03) 의 운영 구조 — CLAUDE.md 규칙, `memory/` (STATE·HANDOFF·decisions·knowledge), memory-curator, `migration/`, `check_memory_size.py` — 를 일반화했다. 이전 판이 없으므로 갱신 항목은 없다.
