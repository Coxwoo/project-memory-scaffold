# REFERENCE — project-memory-scaffold

사람이 읽는 구조 설명서다. 무엇을 어디에 두는지, 규칙마다 왜 그런지 적는다. 적용 절차는 `SKILL.md`, 판마다 바뀐 템플릿 문장은 `CHANGELOG.md`.

이 구조는 WSoC_FPGA 프로젝트 (chip 을 제어하는 FPGA 설계와 벤치 bring-up, 2026-09-22 ~ 10-03) 에서 Claude Code 와 일하며 다듬은 것이다. 아래 "원본에서" 는 그 프로젝트에서 실제로 있었던 일이다. 도메인 내용은 빼고 운영에 관한 것만 남겼다.

## Contents

1. What This Is — and What It Is Not
2. Files and Folders
3. Session Start
4. Roles
5. Size Caps
6. One Place per Fact
7. Delete Finished Work
8. Saves and the Buffer Contract
9. Recording Rules
10. Decision Records
11. Knowledge Documents
12. Migration
13. Document Language
14. Git — Name the Files
15. Safety Rules Grow with the Work
16. Version Marker and Update Mode
17. User Preferences
18. Customizing
19. Several Sessions at Once

## 1. What This Is — and What It Is Not

Claude Code 의 session context 는 session 이 끝나면 사라진다. 이 구조는 프로젝트의 상태·결정·지식을 파일로 남겨, 새 session 이나 다른 Agent 가 파일만 읽고 이어가게 한다.

핵심 원칙 (CLAUDE.md "Core Principles"):

- Agent 는 기억의 소유자가 아니라 사용자다. session context 는 일시적인 작업 기억이다.
- 중요한 상태·결정·지식은 `memory/` 아래 파일로 남긴다.
- source of truth 는 실제 구현이다. memory 와 다르면 구현을 확인하고 memory 를 고친다.
- 불확실한 것은 사실로 적지 않는다 — `TBD`, `unknown`, `unverified`.

왜: 원본에서는 session 을 자주 바꿔 가며 일했다 (2026-10-03 하루에 세 session). session 이 끝나면 context 에만 있던 것은 사라지고 파일만 남았다. memory 가 구현보다 늦는 때도 있었다 — 그래서 구현이 정본이다.

**이 skill 이 만드는 것은 뼈대뿐이다.** 다음은 작업하면서 쌓인다. 처음부터 채우려 하지 않는다.

| 쌓이는 것 | 누가, 언제 |
|---|---|
| 계획서 (범위·단계·완료 기준) | Main Agent 가 사용자와 정한 뒤 |
| 단계별 결과 문서 | Main Agent, 첫 결과가 나올 때 |
| `decisions/` 의 DEC | curator, 결정이 담긴 쪽지를 deep save 할 때 |
| `knowledge/` 문서 | curator, 다시 쓸 사실이 담긴 쪽지를 deep save 할 때 |
| 안전 규칙 | Main Agent 가 사용자와 정할 때마다 한 줄씩 |
| 도메인 폴더와 그 규칙 | Main Agent, 폴더를 만들 때 |

원본에서: 첫 커밋 (2026-09-22) 의 CLAUDE.md 에는 안전 규칙 절이 없었고 프로젝트 설명은 `TBD` 였다. 안전 규칙은 10-01 에 2 개, 10-03 에 7 개가 되었다. 열이틀 사이에 DEC 12 개와 knowledge 문서 14 개가 생겼다. 처음부터 다 정하려 하면 추측이 사실처럼 적힌다.

## 2. Files and Folders

| 경로 | 무엇 | 쓰는 이 | 읽는 때 |
|---|---|---|---|
| `CLAUDE.md` | 지속 규칙만 — 원칙, 안전 규칙, 시작 절차, 역할, memory 구조, 저장, migration, 폴더, 문서 언어 | Main Agent (사용자 승인) | 매 session 자동 |
| `memory/HANDOFF.md` | 인수인계서이자 시작 진입점 — 먼저 할 것, 지금, 다음 작업, 최근 결정, git | curator | 매 session 시작 |
| `memory/STATE.yaml` | 현재 상태만 — 단계, 할 일, 사용자 답 대기, 막힌 것, 진짜 미결 | curator | 매 session 시작 |
| `memory/INDEX.md` | 목차 — 문서마다 "이럴 때 읽는다" 와 상태 (`최신`·`stale`) | curator | 문서를 고를 때 |
| `memory/buffer/` | session 마다 쓰는 쪽지 | 그 session | session 시작 (남은 것이 있으면) |
| `memory/saved/` | 저장한 쪽지의 원문. 아직 본문에 합치지 않은 새 내용 | curator (옮기기만) | stale 문서를 읽을 때 함께 |
| `memory/archive/` | 고쳐 쓰기 전의 원문 | curator | 평소에는 읽지 않는다 |
| `memory/decisions/` | DEC record — 결정과 이유 | curator (쪽지에 적힌 결정) | 그 작업 때 |
| `memory/knowledge/` | 장기 지식, 주제별 규칙·함정 | curator | 그 작업 때 |
| `.claude/agents/memory-curator.md` | 기록 담당 sub-agent 정의 | Main Agent (사용자 승인) | curator 를 부를 때 |
| `docs/` | 사람이 읽는 문서 — 계획서, 단계별 결과, 사양 | Main Agent | 그 작업 때 |
| `migration/` | legacy 인수 구역 | 반입은 Main Agent·사용자, 검토는 curator | legacy 를 다룰 때 |
| `scripts/check_memory_size.py` | 상한, 쪽지, 목차, DEC 번호, deep save 할 때를 검사 | — | 저장한 뒤 |
| `scripts/memory_lock.py` | 저장을 한 번에 하나로 만드는 잠금 | — | 공용 기억에 쓸 때 |
| `work/` | scratch, 다시 만들 수 있는 생성물 | 누구나 | — |

- **CLAUDE.md 에는 규칙만**: CLAUDE.md 는 매 session 자동으로 읽힌다. 거기 둔 것은 매 session 토큰을 쓴다. 상태는 매일 바뀌므로 STATE·HANDOFF 에 둔다. 원본은 처음부터 이렇게 나눴다.
- **결과 문서는 계획서와 따로**: 원본에서는 단계별 결과가 계획서 끝 절에 쌓였는데, 계획서도 시작 때 읽었기 때문에 읽는 양이 커졌다. 2026-10-01 에 결과를 따로 옮기고 계획서는 계획으로 남겼다. 결과 문서는 Main Agent 가 쓴다 — 결과의 해석과 판정은 기술 판단이고, curator 는 기술 판단을 하지 않는다.
- **docs 와 memory**: `docs/` 는 사람이 읽는 문서, `memory/` 는 agent 가 이어가기 위한 기록이다.
- **work/**: 실험과 정식 산출물이 섞이지 않게 한다. 가치 있는 사실은 `knowledge/` 로, 정식 코드·문서는 개발 폴더·`docs/` 로 옮긴다. 기본 `.gitignore` 는 `work/README.md` 만 추적한다. 원본은 다시 만들 수 있는 하위 폴더를 하나씩 무시했다 — 그 방식이 맞으면 `.gitignore` 를 바꾼다.
- **폴더 표**: CLAUDE.md "Folders" 는 폴더마다 무엇을 두는지와 지킬 규칙 한 줄을 적는다 (예: "테스트는 마지막 줄에 `RESULT: PASS/FAIL`"). 원본에서는 "합성 대상 폴더에 testbench 를 넣지 않는다", "다시 만들 수 없는 측정 결과는 커밋한다" 같은 규칙이 이 표에 있었다.

## 3. Session Start

시작 때 읽는 것은 `memory/HANDOFF.md`, `memory/STATE.yaml`, 그리고 `memory/buffer/` 에 남은 쪽지뿐이다 (CLAUDE.md 는 자동으로 읽힌다).

1. HANDOFF — 먼저 할 것, 지금, 다음 작업.
2. STATE — 단계, 할 일, 사용자 답 대기, 미결.
3. `memory/buffer/` 에 남은 쪽지 — 하다 만 일이거나 다른 session 이 하는 일이다.
4. 다른 문서는 INDEX 에서 고른 것만, 그 작업을 할 때.
5. `git status`·`git log -3` 으로 memory 가 repo 와 맞는지 본다. 다르면 구현을 믿고, 고칠 것을 쪽지에 적는다.

왜:

- **적게 읽는다**: 원본의 옛 절차는 CLAUDE.md + STATE + HANDOFF + 계획서를 읽었고, 1,083 줄·약 68k 토큰이었다. 일을 시작하기도 전에 context 의 큰 몫을 썼다. 2026-10-01 에 지금 절차로 바꿔 204 줄·약 7.6k 토큰이 되었다.
- **HANDOFF 가 먼저**: HANDOFF 는 길잡이다. 안전에 관한 주의와 진행 중인 위험 상태를 맨 앞 ("First Things") 에 둔다. STATE 는 목록이다.
- **쪽지를 본다** (v2): 다른 session 이 고치는 파일을 알아야 겹치지 않는다. git 에 모르는 변경이 보일 때 "memory 가 낡았다" 고 오해하지 않는 데에도 필요하다.
- **목차에서 고른다** (v2): 모든 문서를 미리 읽지 않는다. `stale` 문서는 가리키는 쪽지와 함께 읽는다 — 새 내용이 쪽지에 있다.
- **git 과 대조**: memory 는 저장할 때만 바뀌므로 repo 보다 늦을 수 있고, session 이 커밋 없이 끝나기도 한다. 원본 HANDOFF 에는 "커밋하지 않았다 — 다음 session 시작 때 묻는다" 가 남은 날이 있었다.

## 4. Roles

| 역할 | 담당 |
|---|---|
| 분석, 계획, 구현, 디버깅, 기술적 판단과 결정, 자기 쪽지 (buffer) 쓰기 | Main Agent |
| 공용 기억에 쓰기 (fast save·deep save), memory-구현 불일치 확인, legacy 검토 | memory-curator |

왜:

- **판단과 기록을 나눈다**: 기록하는 쪽이 판단까지 하면 기록하면서 결정이 바뀐다. curator 는 기술 결정을 하지 않고, 결정이 필요하면 보고서로 Main Agent 에게 넘긴다. conflict 도 curator 는 사실과 근거만 적는다.
- **curator 는 대화를 보지 못한다**: sub-agent 는 자기 context 에서 시작한다. 그래서 무슨 일이 있었는지는 쪽지에 있어야 하고 (§8), curator 는 쪽지에 없는 이유를 지어내지 않는다.
- **공용 기억에는 curator 만 쓴다** (v2): session 이 여럿이면 저마다 STATE 를 고치다 꼬인다. 쓰는 이를 하나로 좁히고, 잠금으로 한 번에 하나만 들어가게 했다 (§19).
- **Main Agent 의 context 를 아낀다**: memory 문서 여럿을 읽고 고치는 일을 sub-agent 의 context 에서 한다.
- **쓰는 곳을 좁힌다**: curator 는 `memory/` (맡지 않은 쪽지는 빼고) 와 `migration/` 의 `STATUS.yaml`·`MANIFEST.yaml`·`conflicts/` 만 쓴다. CLAUDE.md·코드·docs 는 Main Agent 가 쓴다. curator 의 Bash 는 읽기 전용 확인, 두 스크립트, `memory/` 안에서 옮기고 고치는 데만 쓴다.
- **model·effort 는 선택**: 지정하지 않으면 session 설정을 따른다. 원본은 curator 의 model 과 effort (`xhigh`) 를 고정했다 — 이 skill 을 만들며 읽은 기록에서는 그 이유를 찾지 못했다. 고정하려면 frontmatter 의 주석 두 줄을 푼다. Claude Code 는 `model` (`sonnet`·`opus`·`haiku`·`inherit`·전체 model ID) 과 `effort` (`low`~`max`) 를 지원한다.

## 5. Size Caps

| 파일 | 줄 | 글자 |
|---|---|---|
| `CLAUDE.md` | 130 | 6,000 |
| `memory/HANDOFF.md` | 120 | 9,000 |
| `memory/STATE.yaml` | 80 | 6,500 |

토큰 추정은 글자 × 0.76.

출처 (원본, 2026-10-01): 그 전에는 상한이 없었다. STATE.yaml 이 322 줄·31,032 토큰 (Read 도구가 보고한 값) 까지 커졌다 — 끝난 단계 이력, 파라미터, 설계 요약, 파일 목록이 쌓였다. 시작 때 읽는 양은 1,083 줄·약 68k 토큰이었다. 정본으로 옮겨 204 줄·약 7.6k 토큰으로 줄이고, 다시 커지지 않게 상한을 두었다 (사용자 승인). 0.76 은 그 STATE 의 토큰 수를 글자 수로 나눈 값이고 한국어 본문 기준이다. 다른 언어로 쓰면 비율이 다를 것이다 (unverified) — 한 번 재서 `TOKENS_PER_CHAR` 를 바꾼다.

규칙:

- 상한은 CLAUDE.md 에도 적혀 있다 — 머리 줄 (CLAUDE.md 자신), "Memory" 표 (STATE·HANDOFF). 규칙을 더하는 Main Agent 가 스크립트를 돌리기 전에도 알 수 있게 한다.
- fast save 가 끝날 때마다 `check_memory_size.py` 로 확인한다. 결과는 `OK`, `DEEP SAVE DUE` (§8), `OVER` (CLAUDE.md 가 상한을 넘음), `FAIL` (목차에 없는 문서, 겹친 번호처럼 고쳐야 할 것).
- **HANDOFF·STATE 는 조금 넘어도 된다** (v2): 두 파일이 상한에 꽉 차면 한 줄 더할 때마다 다른 줄을 깎게 된다. 시험에서 정리 시간의 4분의 1이 여기에 들었다. 그래서 fast save 는 다듬지 않고, 상한의 1.2 배를 넘으면 deep save 가 10 % 여유를 두고 줄인다.
- 줄일 때는 정본으로 옮긴다 (§6). 옮길 곳이 없으면 줄이지 말고 보고한다 — 요약하다 사실을 잃지 않으려는 것이다.
- **결정·지식 문서에는 8,000 자 알람을 둔다** (v2): v1 은 "필요할 때만 읽으므로 크기보다 한 문서 한 주제가 중요하다" 고 보고 상한을 두지 않았다. 석 달 뒤 프로젝트 10 개를 재니 문서 143 개 가운데 52 개가 8,000 자를 넘었고, 이들이 전체 토큰의 75 % 였다. 가장 큰 문서는 약 45k 토큰으로 시작할 때 읽는 양의 서너 배였다. 상한이 있는 파일에서 밀려난 내용이 상한 없는 곳에 쌓인 것이다. 다만 알람일 뿐이다 — 넘으면 나눌지 보고, 같이 읽히는 내용이면 그대로 둔다.
- Claude Code 는 CLAUDE.md 의 block HTML 주석을 context 에 넣지 않는다 (Claude Code 문서). 그래도 검사 스크립트는 파일 글자를 그대로 센다 — 템플릿의 예시 주석은 채운 뒤 지운다. 마지막 줄의 판 표식 주석만 남는다.
- 참고: 2026-10-03 원본은 CLAUDE.md 103/110 줄·4,779/5,000 자, HANDOFF 104/120 줄·8,821/9,000 자, STATE 53/80 줄·5,659/6,500 자였다. 상한 안이지만 CLAUDE.md·HANDOFF 는 거의 찼다. v2 에서 저장 규칙이 늘어 CLAUDE.md 상한을 110 줄·5,000 자에서 130 줄·6,000 자로 올렸다. 뼈대를 채우면 약 90 줄·4,150 자라서, 안전 규칙과 폴더 행에 약 40 줄·1,850 자가 남는다. Claude Code 문서는 CLAUDE.md 를 200 줄 안쪽으로 권한다 — 130 줄은 그보다 엄격하다.

## 6. One Place per Fact

사실 하나는 정본 한 곳에만 자세히 쓰고, 다른 곳에는 위치만 적는다. 옮기되 복사하지 않는다.

| 무엇 | 정본 |
|---|---|
| 결정과 이유 | `memory/decisions/` 의 DEC |
| 규칙·함정 | 주제별 `memory/knowledge/` 문서 |
| 파라미터 | DEC·knowledge |
| 단계별 결과 | 결과 문서 (Main Agent) |
| 지금 상태·할 일·미결 | `memory/STATE.yaml` — 한 줄과 상세 위치 |
| 아직 합치지 않은 새 내용 | `memory/saved/` 의 쪽지 (INDEX 가 가리킨다) |
| 문서 목록 | `memory/INDEX.md` |
| 이어가는 순서와 길잡이 | `memory/HANDOFF.md` |
| 운영 규칙 | `CLAUDE.md`, `migration/README.md` |
| 이력 | git |

왜:

- 사본은 따로 늙는다. 한 곳만 고치면 다른 곳이 틀린 채 남고, 다음 Agent 는 어느 쪽이 맞는지 모른다.
- 원본 STATE 가 322 줄이 된 데에는 DEC·knowledge·결과 문서에 이미 있는 파라미터와 요약의 사본도 한몫했다. 정리 때 지운 것은 모두 다른 정본에 있었다.
- **지우기 전에 정본에 있는지 확인한다.** 원본은 2026-10-01 정리 때 옛 STATE·HANDOFF·CLAUDE.md 의 토큰 1,973 개를 정본과 자동 대조한 뒤 지웠다. 정본에 없으면 먼저 옮긴다.
- STATE 와 HANDOFF 도 서로 반복하지 않는다. STATE 는 목록, HANDOFF 는 순서와 길잡이다.

## 7. Delete Finished Work

끝난 일과 닫힌 미결은 STATE·HANDOFF 에서 지운다. 결과는 결과 문서와 git 이력에 남는다. HANDOFF 의 "Recent Decisions" 는 최근 두 session 치만 둔다 — 오래된 결정은 DEC 에 있다.

왜: 원본의 첫 STATE 형식은 `status.completed` 목록에 끝난 일을 쌓았고, curator 규칙도 "끝난 작업은 `completed` 로" 였다. 그 목록과 이력이 쌓여 STATE 가 322 줄이 되었다. 2026-10-01 에 "지운다" 로 바꿨다. 시작 때 읽는 파일은 "지금" 만 담아야 짧게 유지된다.

## 8. Saves and the Buffer Contract

v1 은 checkpoint 마다 curator 를 불러 STATE·HANDOFF·DEC·knowledge 를 한 번에 고쳤다. 이 scaffold 로 일한 프로젝트들에서 그렇게 한 정리 184 번을 재니 모두 약 24 시간이었다. 한 번에 보통 4–12 분이고, 55 % 가 읽고 대조하는 시간이었다. 그동안 사람은 기다렸다. v2 는 이것을 둘로 나눴다.

| | fast save | deep save |
|---|---|---|
| 하는 일 | 쪽지를 원문 그대로 보관하고 목차·STATE·HANDOFF 만 맞춘다 | stale 문서를 구현과 대조하고, 쌓인 쪽지를 합쳐 고쳐 쓴다 |
| 기다리나 | 기다린다 | 뒤에서 돈다 |
| 때 | 쪽지의 "끝나는 기준" 을 채웠을 때, 다른 session 이 그 결과를 쓸 때 | 한 문서에 쪽지가 3 장 쌓였을 때 그 문서만, `phase` 를 바꿀 때 쪽지가 달린 stale 모두, STATE·HANDOFF 가 상한의 1.2 배를 넘었을 때 그 파일 |

왜:

- **쪽지를 옮겨 적지 않는다**: 처음 만든 fast save 는 쪽지의 내용을 DEC·knowledge 에 덧붙였다. 10 분이 걸려 v1 (12.5 분) 과 별로 다르지 않았다. 이미 정리된 글을 다시 쓰고 있었던 것이다. 원문을 보관하고 위치만 적게 하자 6.3 분이 됐다. 옮겨 적다가 틀릴 일도 없다.
- **안 한 일을 표시한다**: 가볍게 저장하면 옛 문서가 낡은 채 남는다. 그래서 목차에 `stale` 을 붙이고 새 내용이 있는 쪽지를 가리킨다. 시험에서 처음 보는 agent 가 deep save 전의 memory 만 읽고 22 문제를 모두 맞혔고, "표시가 없었으면 네 문제를 틀렸을 것" 이라고 했다.
- **`stale` 은 내용에만 쓴다**: 길어진 파일에도 붙였더니 "낡았다" 는 뜻과 섞여 읽는 이가 헷갈렸다. 크기는 스크립트가 센다.
- **deep save 는 드물게**: 품질은 좋지만 비싸다. 24,500 자 문서 하나에 17 분·약 52 만 토큰이 들었다. 표시가 있으면 급하지 않으므로, 한 문서에 쪽지가 3 장 쌓일 때까지 기다린다. 처음에는 "stale 5 개" 로 하려 했지만, 저장 한 번에 10 개가 붙어 매번 돌게 되는 것을 보고 바꿨다. 3 은 어림값이다 (`NOTES_PER_DOC`).
- **덧붙이기만 하지 않는다**: v1 의 Addendum 은 문서를 끝없이 키웠다 (§10). deep save 는 맨 위의 결론을 고쳐 쓴다. 시험에서 같은 문서가 v1 방식으로는 24,500 자에서 27,700 자로 늘었고, deep save 뒤에는 15,100 자와 따로 읽히는 5,800 자로 나뉘었다. 구현과 달라진 옛 문장도 이때 찾았다.

쪽지 (`memory/buffer/TEMPLATE.md`) 가 curator 와의 계약이다.

- **이유를 지어내지 않는다**: curator 는 대화를 보지 못한다. 쪽지에 없는 이유를 쓰면 그것은 추측이고, 파일에 적히는 순간 다음 Agent 에게는 사실이 된다. 이유가 없으면 `Reason: not provided — Main Agent 확인 필요` 로 남기고 보고한다. 원본에서: 사용자가 "… 로 통일하기로 합의한 부분이다. 기억해두어라" 라고만 한 결정이 있었다. 기록은 사용자 원문과 함께 "(누구와의 합의인지, 기술적 이유는 전달되지 않았다)" 로 남았다. 이유가 비어 있다는 것도 정보다 — 나중에 그 결정을 다시 볼 때 무엇을 물어야 하는지 알려 준다.
- **안 된 시도**: 다음 session 이 같은 막다른 길을 다시 걷지 않게 한다.
- **끝나는 기준을 먼저 적는다**: "정리할 필요가 있을 때" 는 사람마다 답이 다르다. 무엇이 되면 끝인지 적어 두면 저장할 때가 저절로 정해진다.
- **항목에 번호를 붙인다**: 목차와 STATE 가 `saved/<파일> 3` 처럼 가리킨다.
- **매번 묻지 않는다**: 쪽지와 저장은 `memory/` 만 고치고 원문이 남는다. 저장할 때마다 승인을 기다리면 기다림을 줄인 뜻이 없다. 그래서 scaffold 를 놓을 때 한 번 승인받고 CLAUDE.md 에 적어 둔다. "바꾸기 전에 승인" 같은 전역 규칙 (§17) 이 있으면 그 예외다.
- **갈 곳이 없는 항목도 적어 둔다**: 새 프로젝트에는 stale 이 붙을 문서가 없다. `new DEC`·`new doc` 로 적어 두면 쌓였을 때 검사 스크립트가 알려 준다.
- **일하면서 적는다**: session 이 갑자기 끊겨도 쪽지는 남는다. context 가 압축될 때도 그렇다 — Claude Code 는 대화를 요약으로 바꾸고 CLAUDE.md 는 파일에서 다시 읽는다 (Claude Code 문서). 그래서 압축 뒤에 쪽지를 다시 읽으라는 규칙을 CLAUDE.md 에 두었다. 덜 끝난 채 닫을 때도 저장하지 않고 쪽지만 지금 상태로 고친다.

## 9. Recording Rules

- **확인 안 된 것은 `unverified`**: 원본이 들여온 legacy 기록에는 "반드시 특정 버전을 써야 한다" (확인해 보니 더 새 버전도 동작했다), "실행할 때마다 다시 초기화해야 한다" (실제로는 전원을 끈 경우만), "원본 데이터를 잃어 재분석할 수 없다" (그 뒤 보존 조치로 사실이 아니게 되었다) 같은 주장이 있었다. unverified 로 들여왔기 때문에 규칙이 되지 않았고, 확인한 뒤 정정을 적을 수 있었다. knowledge 문서 머리의 `Status` 에도 무엇이 verified 이고 무엇이 사용자 진술 (unverified) 인지 나눠 적는다.
- **사용자 원문은 바꾸지 않고 옮긴다**: 사용자의 짧은 말에는 확신의 정도와 범위가 담긴다. 원본에서 사용자가 "그대로 사용해도 될 것 같다. 이전에 … 잘못 잰것같다." 라고 한 것을 "사용자가 확인했다" 로 바꾸면 추정이 확인이 된다. "만들어졌다" 한 마디가 무엇을 확인한 것인지는 원문이 있어야 나중에 다시 판단할 수 있다. 원본은 2026-10-01 정리 때 사용자 원문을 바꾸지 않고 정본으로 옮겼고, curator 규칙에 "검증된 수치와 사용자 원문 인용은 바꾸지 않고 그대로 옮긴다" 를 넣었다.
- **누가, 언제**: 규칙과 결정에 `(사용자 YYYY-MM-DD)`, `(Main Agent 판단)` 을 붙인다. 누가 정했느냐에 따라 다시 열 수 있는 사람이 다르다 — Main Agent 판단은 Main Agent 가 다시 볼 수 있지만 사용자 결정은 사용자에게 묻는다. 원본 STATE 에는 "[미결 — Agent 가 임의로 정하지 않는다]", "사용자 결정을 다시 여는 항목이 아니다" 같은 표시가 있었다.
- **남기지 않을 것**: 사소한 선택, 일회성 작업 로그, 대화 그대로, 코드를 읽으면 바로 알 수 있는 것.

## 10. Decision Records

`memory/decisions/DEC-NNN-short-slug.md`, 틀은 `TEMPLATE.md` (Date, Status, Decided by, Related / Context, Decision, Reason, Alternatives Considered, Consequences).

- 남길 것: 나중에 "왜 이렇게 했지?" 가 나올 결정 — 아키텍처, 인터페이스, 핵심 파라미터, tool 선택, 접근 방식 변경.
- 뒤집히면 새 DEC 를 쓰고 옛 DEC 의 Status 를 `superseded by DEC-NNN` 으로 바꾼다. 옛 DEC 는 지우지 않는다 — 왜 바뀌었는지의 근거다.
- **세부는 합친다** (v2): 결정은 그대로이고 실측·확인·세부가 더해지면 새 DEC 를 만들지 않는다. 새 DEC 를 만들면 결정이 둘로 나뉘어 어느 쪽이 현재인지 헷갈린다. 새 내용은 쪽지로 보관했다가 deep save 때 해당 절에 합치고, 뒤집힌 값은 `## Change History` 에 한 줄로 남긴다. v1 은 끝에 `## Addendum` 을 더하게 했다. 석 달 뒤 가장 큰 DEC 넷은 80–94 % 가 Addendum 이었고, 본문의 옛 값이 표시 없이 남아 있었다.
- 이유가 없으면 지어내지 않는다 (§8).
- **운영 규칙은 DEC 로 남기지 않는다**: 원본에서 사용자가 memory 시스템과 migration 정책을 DEC 로 남기지 않기로 했다. 운영 규칙의 정본은 CLAUDE.md 와 `migration/README.md` 다.

## 11. Knowledge Documents

`memory/knowledge/<topic>.md`, 기준은 `memory/knowledge/README.md`, 목록은 `memory/INDEX.md`.

- 머리에 `Last verified`, `Status` (verified | unverified | outdated), `Source`.
- 한 파일 한 주제. 같은 주제가 있으면 새로 만들지 않고 갱신한다. 새로 만들면 `memory/INDEX.md` 에 한 줄을 더한다 — INDEX 가 문서를 찾는 입구다.
- **목차에는 "언제 읽나" 만 쓴다** (v2): v1 의 Index 는 주제를 적는 칸이었고, 내용 요약과 측정값이 쌓여 한 줄이 2,000 자 가까이 된 프로젝트가 있었다. 목차가 문서의 사본이 되면 따로 늙고, 목차를 읽는 데도 토큰이 든다. 한 프로젝트를 v2 로 올려 보니 옛 Index 는 문서 24 개에 약 9,900 자였고, 새 INDEX 는 파일 이름을 끝까지 쓰고도 58 개에 약 6,000 자였다.
- **나누는 기준은 크기가 아니라 따로 읽히는가다** (v2): 큰 문서 52 개 가운데 45 개는 있던 제목 단위로 나눌 수 있었고, 나머지 7 개는 대부분 긴 목록이나 표였다. 이런 것은 나누지 않고 필요한 줄만 검색해서 읽는다. agent 가 늘 문서를 통째로 읽는 것도 아니다 — 큰 문서를 읽은 493 번 가운데 45 % 는 일부만 읽었다. 그래서 문서 맨 위에 결론과 절 목록을 둔다.
- **벡터 검색은 아직 쓰지 않는다**: 문제는 문서를 못 찾는 것이 아니라 찾은 문서가 너무 큰 것이었다. 비슷한 글을 찾아 줄 뿐 어느 쪽이 최신 결정인지 모르고, 색인이라는 사본이 하나 더 생긴다. 문서가 수백 개가 되어 목차로 찾기 어려워지면 다시 본다.
- **주제별 규칙과 함정은 그 주제 문서에** 둔다. STATE·HANDOFF 에 두지 않는다 — 원본 STATE 가 커진 이유 중 하나였다.
- 팁: 헷갈리기 쉬운 용어가 있는 프로젝트라면 `knowledge/terminology.md` 를 정본으로 두고 CLAUDE.md "Document Language" 에서 가리킨다. 원본에서는 비슷한 이름의 PCB 가 여럿이라 기록마다 용어가 섞였고, 사용자가 용어를 바로잡은 뒤 이 방식으로 고정했다.

## 12. Migration

기존 Agent·Session·작업 폴더의 과거 결과는 `migration/` 을 통해서만 받아들인다 (`migration/README.md`).

```text
incoming/<source-id>/ 반입                                (unreviewed)
→ curator: inventory·분류·중복·conflict·승격 후보         (reviewing)
→ Main Agent: 채택·conflict 판단                         (promoting)
→ 채택된 것만 memory/ 또는 개발 폴더로
→ archive/<source-id>/                                   (migrated | rejected)
```

왜:

- **들어온 자료는 공식 사실이 아니다**: 다른 Agent 의 결과에는 확정 사실, 시뮬 결과, 제안, 가정이 섞여 있다 — 원본의 legacy agent 들 스스로 그렇게 경고했다. 검토를 거쳐 채택한 것만 승격한다.
- **통째로 복사하지 않는다**: memory 가 legacy 의 크기만큼 커지고, 검증 안 된 것이 섞인다.
- **원본을 고치지 않는다**: 무엇을 받았는지가 근거로 남아야 한다. `.gitattributes` 가 `incoming/`·`archive/` 를 바이트 그대로 보존하는 것도 같은 이유다 — 원본에서는 legacy 파일을 BOM·CRLF 까지 md5 로 추적했다.
- **완료 기준**: 이전 Agent·Session 을 다시 열지 않아도 이 repository 와 memory 만으로 이어갈 수 있는 상태.

원본에서 정한 방식 (`migration/README.md` "Practices"):

- **점진 승격** (2026-09-23 판단): formal 검토를 한 번에 하지 않고, 필요할 때 필요한 항목만 승격하며 `STATUS.yaml` `promoted_to` 에 출처와 함께 적었다. 근거 — 승격 시점에 그 자료를 실제로 쓰므로 검증이 사용과 함께 이뤄진다. formal 검토를 먼저 하면 쓰지도 않을 자료까지 판단해야 한다. 큰 conflict 는 이미 DEC 로 닫혀 있었다. 다만 후보끼리 모순이 보이거나 archive 로 끝내려 할 때는 formal 검토를 한다.
- **(참조만)**: 인용만 하고 채택하지 않은 것도 `promoted_to` 에 남겨 근거를 거슬러 갈 수 있게 했다.
- **legacy 의 자체 MANIFEST** (2026-09-22 판단): 다른 형식이어도 정규화하지 않았다 — 원본 무수정 대상이고, 남의 문서에 우리 판단을 적으면 원본과 판단이 섞인다. 채택 상태는 `STATUS.yaml` 에 적었다.
- **partially_resolved** (2026-09-23): 일부만 해소된 항목을 `resolved_decisions` 에 넣으면 닫힌 것으로 읽히고, `pending_decisions` 에만 두면 확인된 부분이 사라져서 key 를 따로 두었다.
- **정정은 우리 쪽에**: legacy 주장이 틀린 것으로 드러나도 원본은 두고, 정정을 승격된 문서와 `STATUS.yaml` 의 notes 에 적었다.

이 skill 이 더한 것:

- **작업이 있는 폴더 (B)**: 이전 기록 (옛 CLAUDE.md, handoff·notes 등) 을 `incoming/<source-id>/` 로 옮겨 같은 흐름을 태운다. 옛 CLAUDE.md 를 그대로 두면 옛 규칙과 새 규칙이 동시에 지시로 들어가 부딪치고, 옛 기록은 검증 전 주장이기 때문이다. 코드와 사람 문서는 제자리에 둔다 — 구현이 정본이고, 옮기면 링크와 빌드가 깨진다.
- **`CLAUDE.md.orig`**: 옮긴 CLAUDE.md 는 이름만 바꾼다. Claude Code 는 하위 폴더의 CLAUDE.md 를 그 폴더의 파일을 읽을 때 지시로 불러온다 (Claude Code 문서) — 이름을 그대로 두면 검토하는 동안 옛 규칙이 지시로 섞인다.
- **안전 규칙은 바로 옮길 수 있다**: 옛 CLAUDE.md 의 안전 규칙이 검토를 기다리는 동안 빠지면 위험하다. 적용할 때 사용자가 고른 것만 새 CLAUDE.md 로 바로 옮기고 `promoted_to` 에 적는다.
- **옮기기는 따로 커밋한다**: 옮기기와 새 CLAUDE.md 를 한 커밋에 넣으면 그 커밋은 rename 이 아니라 "CLAUDE.md 수정 + CLAUDE.md.orig 추가" 로 보인다. 옮기기만 먼저 커밋하면 그 커밋이 rename 100% 로 남아 무엇이 옮겨졌는지 검토하기 쉽다. 그 커밋은 경로 없이 `git commit` 으로 index 만 담는다 — `git commit -- CLAUDE.md …` 처럼 경로를 주면 작업 트리의 새 CLAUDE.md 가 들어가 rename 이 깨진다. (둘 다, 그리고 `git log --follow` 가 두 경우 모두 옛 이력을 찾는 것도 이 skill 을 만들 때 git 2.55 로 확인했다.)
- **git 이 추적하지 않던 기록은 해시를 남긴다**: 추적하던 파일은 git 이 rename 으로 내용을 보증하지만, 추적하지 않던 파일은 옮기기 전후의 sha256 을 `STATUS.yaml` 의 notes 에 적어 둔다.

## 13. Document Language

memory 문서와 규칙 문서의 본문은 정한 언어 (기본 한국어) 로 쓴다. 식별자, 기술 용어, 파일명, YAML key, 절 제목은 영어를 유지한다.

왜:

- 본문은 사용자가 가장 빨리 읽는 언어로 쓴다.
- 식별자·파일명·key 는 코드와 같아야 grep 으로 찾힌다.
- 절 제목을 영어로 고정하면 본문 언어가 달라도 문서끼리 가리키는 이름 (HANDOFF "Where to Read", CLAUDE.md "Memory") 이 같고, 갱신 모드가 절을 찾을 수 있다. 원본의 CLAUDE.md·HANDOFF 는 실제로는 한국어 절 제목을 썼다 — 이 skill 은 원본이 적어 둔 규칙대로 영어로 맞췄다.

## 14. Git — Name the Files

커밋은 사용자 확인 뒤, 커밋할 파일을 지정해서 한다. `git add -A`·`git add .` 를 쓰지 않는다.

왜: 작업 폴더에는 커밋하면 안 되는 untracked 파일이 생긴다. 원본에서는 다른 도구용 지시 파일 (사용자가 "무시하라, 너를 위한 게 아니다" 라고 한 파일), 그 PC 에만 두는 설치 파일 폴더, 서드파티 프로그램이 만든 로그 폴더가 있었다. `git add -A` 한 번이면 다 들어간다. 원본은 커밋 전에 목록을 보여 확인받았고, session 이 끝날 때까지 승인이 없으면 커밋하지 않고 HANDOFF 의 git 절에 대기 목록을 남겼다.

HANDOFF "Git" 의 두 줄 — `이 파일을 쓸 때의 HEAD`, `커밋 대기` — 가 그 기록 자리다. HANDOFF 를 담은 커밋은 그 HEAD 다음에 생기므로 "마지막 커밋" 이 아니라 "쓸 때의 HEAD" 로 적는다. 커밋하기 직전에 `커밋 대기` 를 "없음" 으로 고치면 다음 session 의 git 대조가 어긋나지 않는다.

쪽지 (`buffer/`) 와 `saved/`·`archive/` 도 git 에 넣는다. 다른 session 의 쪽지는 그 session 이 커밋한다 — 파일을 지정해서 커밋하므로 섞이지 않는다.

## 15. Safety Rules Grow with the Work

템플릿의 "Safety Rules" 에는 커밋 규칙 하나만 있다. 나머지는 사용자와 정할 때마다 한 줄씩 더한다.

- 형식: 무엇을 — 묻고 한다 / 알리고 묻지 않고 한다 / 묻지 않는다 / 하지 않는다 — 와 그 영향, 출처 `(사용자 YYYY-MM-DD)`. 사용자 원문이 있으면 인용한다.
- 원본에서: 실물 장비를 다루는 작업이 시작되면서 규칙이 늘었다. 되돌릴 수 없거나 실물을 구동하는 동작은 매번 허락, 자주 쓰는 되돌릴 수 있는 동작은 "묻지 않고 실행하되 실행 전에 한 줄 알림", 읽기 전용 확인은 묻지 않음. 사용자가 범위를 넓혀 줄 때마다 날짜와 함께 고쳤다.
- 채팅의 승인과 Claude Code 권한 설정은 별개다. 원본에서 채팅으로 승인받은 명령을 권한 분류기가 막은 적이 있다 — 우회하지 않고, 사용자가 직접 실행하거나 권한 규칙을 더하게 했다.
- 정본은 CLAUDE.md 다. HANDOFF "First Things" 에는 요점과 위치만 둔다.

## 16. Version Marker and Update Mode

이 skill 로 만든 프로젝트의 CLAUDE.md 마지막 줄에 `<!-- project-memory-scaffold vN -->` 이 남는다. HTML 주석이라 context 에는 들어가지 않는다.

- 적용할 때 이 표식으로 경우를 가린다: 없으면 A (새) 또는 B (작업 있음), 있으면 C (갱신).
- **C 는 migration 으로 보내지 않는다.** 이미 이 구조이므로 템플릿이 바뀐 곳만 diff 로 보이고, 승인한 것만 고친다. 프로젝트 고유 내용 (안전 규칙, 폴더 행, STATE·HANDOFF 의 값, DEC·knowledge, STATUS 의 entry) 은 건드리지 않는다.
- **판 관리**: `VERSION` 이 현재 판, `CHANGELOG.md` 가 판마다 바뀐 문장 (파일, 절, old, new, 이유) 이다. 프로젝트 파일은 채워지고 고쳐지므로 템플릿과 통째로 diff 하면 프로젝트 내용까지 차이로 나온다 — 바뀐 문장만 적어 두면 그 문장만 찾아 바꿀 수 있다. 거의 다 바뀐 파일은 `replace-file` 로 적고, 프로젝트가 고친 곳은 git 태그 (`vN`) 의 옛 템플릿과 견주어 찾는다. 목록이 맞는지는 이전 판 템플릿에 모두 적용해 새 판과 같아지는지로 확인한다.
- **C0**: 표식은 없는데 같은 구조인 폴더 (이 skill 이전에 손으로 만든 원본 프로젝트 같은 경우) 는 사용자에게 물어 C 로 다룬다 — 규칙 부분을 절마다 비교해 고르고, 끝나면 표식을 더한다.

## 17. User Preferences

이 skill 을 만든 사용자의 전역 선호다. 지금 Windows PC 의 `~/.claude/CLAUDE.md` 에 있고, 영어 원문은 `snippets/global-CLAUDE.md` 에 그대로 옮겨 두었다.

1. 사용자에게는 항상 한국어로 답한다 (요청이 영어여도). 코드·명령·파일 경로·식별자·기술 용어는 번역하면 덜 분명해질 때 원래 말로 둔다.
2. 무엇이든 바꾸기 전에 방법과 고칠 내용을 설명하고, 명시적 승인을 받은 뒤 진행한다.
3. 작업 폴더 밖은 명시적 허락 없이 고치지 않는다.

Mac 으로 옮기는 두 방법:

**(1) 전역 — 권장.** Mac 의 `~/.claude/CLAUDE.md` 에 넣으면 모든 프로젝트에 적용되고, 프로젝트 CLAUDE.md 상한을 쓰지 않는다. 이미 있는지 먼저 본다:

```bash
grep -n "Always respond to the user in Korean" ~/.claude/CLAUDE.md
```

없으면 덧붙인다:

```bash
mkdir -p ~/.claude && cat ~/.claude/skills/project-memory-scaffold/snippets/global-CLAUDE.md >> ~/.claude/CLAUDE.md
```

`~/.claude/CLAUDE.md` 는 작업 폴더 밖이다 — Claude 에게 시키려면 허락을 준다.

**(2) 프로젝트 절.** `snippets/project-user-preferences.md` (한국어, 약 300 자) 를 프로젝트 CLAUDE.md 의 "User Preferences" 절로 넣는다 (SKILL.md Step 2 의 질문 11). repo 와 함께 옮겨 다니므로 다른 기기와 다른 사람에게도 적용된다. 그것이 원하는 것일 때만 쓴다.

이 skill 의 절차도 같은 원칙을 따른다 — Step 3 에서 계획을 보이고 승인받기 전에는 쓰지 않는다.

## 18. Customizing

| 바꿀 것 | 고칠 곳 |
|---|---|
| 상한 | CLAUDE.md 머리 줄과 "Memory" 표, `memory/STATE.yaml` 첫 줄, `memory/HANDOFF.md` 첫 인용 줄, `scripts/check_memory_size.py` 의 `CAPS` |
| 토큰 비율 | `scripts/check_memory_size.py` 의 `TOKENS_PER_CHAR` (보고된 토큰 수 ÷ 글자 수) |
| Python 명령 | CLAUDE.md "Saves", curator "Writing to Shared Memory"·"Fast Save", STATE·HANDOFF 첫 줄, 두 스크립트의 docstring 과 `RUN_CMD` |
| 결과 문서 경로 | CLAUDE.md "Memory", curator "One Place per Fact", STATE·HANDOFF 머리, `docs/README.md` |
| deep save 하는 때, 큰 문서 알람 | `scripts/check_memory_size.py` 의 `NOTES_PER_DOC`, `OVER_RATIO`, `DOC_CHARS` |
| 저장을 기다리는 시간 | `scripts/memory_lock.py` 의 `WAIT_S`, `ABANDONED_S` |
| 정본 추가 (예: 산출물 목록) | curator "One Place per Fact" 의 정본 목록 |
| STATE key | 지금 상태를 담는 key 는 더해도 된다 (예: `environment` — 장비·서버·배포를 마지막으로 확인한 상태). 원본에는 PCB·장비의 마지막 상태를 담는 key 가 있었다. 이력은 두지 않는다 |
| scratch 폴더 이름 | `.gitignore`, CLAUDE.md "Folders", `work/README.md`, curator "Do Not" |
| 폴더별 규칙 | CLAUDE.md "Folders" 의 그 폴더 행 |

## 19. Several Sessions at Once

v2 를 만든 까닭이다. 한 프로젝트에서 발표 자료를 만들면서 다른 일을 함께 돌리고 싶은데, v1 은 한 번에 agent 하나를 전제로 했다. 새 폴더를 파서 scaffold 를 또 놓으면 꼬이지는 않지만, 파일을 새로 다 깔아야 하고 기억이 둘로 쪼개진다.

무엇이 꼬이나 — 임시 저장소에서 두 갈래로 나눠 v1 방식으로 저장한 뒤 합쳤다.

- STATE, HANDOFF, knowledge 목록이 충돌했다. 두 갈래가 같은 줄을 고쳤기 때문이다.
- DEC-004 가 두 개 생겼다. 둘 다 "마지막 번호는 003" 을 읽고 다음 번호를 썼다. 파일 이름이 달라 git 은 알려 주지 않았고, v1 의 검사도 OK 를 냈다.
- 한쪽을 골라 충돌을 풀면 다른 쪽의 할 일과 상태가 사라졌다.

어떻게 막나:

| 막는 것 | 방법 |
|---|---|
| 같은 파일에 동시에 쓰기 | session 은 자기 쪽지에만 쓴다. 공용 기억에는 curator 만, `memory_lock.py` 로 한 번에 하나씩 |
| 번호가 겹치기 | DEC 번호는 deep save 때 붙인다. 겹치면 검사가 `FAIL` 을 낸다 |
| 두 session 이 같은 작업 파일을 고치기 | 쪽지의 "고치는 파일" 을 먼저 적고, 시작할 때 다른 쪽지를 본다 |
| 옛 내용으로 일하기 | `stale` 문서는 쪽지와 함께 읽는다. 다른 session 의 결과가 필요하면 그 쪽지와 INDEX 를 다시 읽는다 |
| 반대되는 결정 | curator 가 고르지 않고 보고한다 |

잠금은 쓰는 동안에만 건다. 읽고 생각하는 데 몇 분이 걸리므로 그동안 잠그면 다른 저장이 모두 기다린다. 대신 잠근 뒤에 파일이 그사이 바뀌었는지 보고, 바뀔 줄만 고친다. deep save 의 새 본문은 `memory/.draft-…` 에 미리 써 두었다가 잠근 뒤에 옮긴다.

할 수 없는 것:

- worktree 로 폴더를 나누면 잠금이 서로 보이지 않는다. 쪽지와 `saved/` 는 파일이 저마다 달라 합칠 때 부딪치지 않지만, INDEX·STATE·HANDOFF 는 부딪칠 수 있다. 갈래에서는 쪽지만 쓰고, 합친 뒤 본 폴더에서 저장한다.
- 바깥 기기나 프로그램 하나를 두 session 이 함께 쓰는 문제는 풀어 주지 않는다. 그런 일은 한 session 에만 맡긴다.
- Codex 같은 다른 도구는 CLAUDE.md 와 curator 를 저절로 읽지 않는다. 쪽지와 공용 기억은 평범한 글 파일이라 함께 쓸 수 있지만, 그 도구가 규칙을 읽게 하는 방법은 이 판에 없다.
