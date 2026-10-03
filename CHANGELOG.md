# CHANGELOG

판마다 템플릿 (`templates/`) 에서 바뀐 문장을 적는다. 갱신 모드 (SKILL.md "Update Mode (C)") 는 프로젝트의 표식 `project-memory-scaffold vN` 보다 새 판의 항목만 읽어, 프로젝트 파일에서 `old` 를 찾아 diff 로 제안한다.
판 번호는 템플릿이 바뀔 때만 올린다. SKILL.md·REFERENCE.md·README.md 만 바뀌면 프로젝트 파일이 달라지지 않으므로 올리지 않는다.

## Entry Format

```text
## vN — YYYY-MM-DD

### vN-K — <한 줄 요약>
- file: <프로젝트 쪽 경로 — 예: .claude/agents/memory-curator.md, CLAUDE.md>
- section: <절 제목>
- change: add | replace | remove | new-file
- old: |     (replace·remove) 이전 판 템플릿의 문장 그대로. {{…}} 는 그대로 두면 갱신 모드가 프로젝트에서 채운 값과 맞춰 본다
    <text>
- after: |   (add) 이 문장 바로 뒤에 넣는다. 없으면 절 끝
    <text>
- new: |     (add·replace·new-file) 새 판의 문장 그대로
    <text>
- why: <바꾼 이유>
- project_content: no   (yes 면 프로젝트 고유 내용에 닿는다 — 갱신 모드가 늘 나란히 보이고 묻는다)
```

## v1 — 2026-10-04

- 첫 판. WSoC_FPGA 프로젝트 (2026-09-22 ~ 10-03) 의 운영 구조 — CLAUDE.md 규칙, `memory/` (STATE·HANDOFF·decisions·knowledge), memory-curator, `migration/`, `check_memory_size.py` — 를 일반화했다. 이전 판이 없으므로 갱신 항목은 없다.
