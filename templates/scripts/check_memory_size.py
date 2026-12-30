"""memory 검사 (CLAUDE.md "Memory"·"Saves", .claude/agents/memory-curator.md).

    {{PYTHON_CMD}} scripts/check_memory_size.py

보는 것: 시작 때 읽는 파일의 상한, 남은 쪽지 (buffer), 목차 (INDEX) 의 stale 과 빠진 문서, DEC 번호 중복, 충돌 표식, 큰 문서.
deep save 를 할 때가 된 문서를 찍는다 — 사람이 세지 않게 하려는 것이다.
출력은 ASCII 영어다 — 콘솔 인코딩과 문서 언어에 상관없이 같게 보이도록.
"""
import collections
import os
import re
import sys

# ---- 설정 (프로젝트마다 바꿀 수 있다) -----------------------------------------
RUN_CMD = "{{PYTHON_CMD}} scripts/check_memory_size.py"   # 사람에게 보여 줄 실행 명령 (CLAUDE.md 와 같게)

# (프로젝트 루트 기준 경로, 줄 상한, 글자 상한). 바꾸면 CLAUDE.md 머리 줄과 "Memory" 표, STATE·HANDOFF 첫 줄도 같이 고친다.
CAPS = [
    ("CLAUDE.md", 130, 6000),
    ("memory/HANDOFF.md", 120, 9000),
    ("memory/STATE.yaml", 80, 6500),
]

# 토큰 추정 비율 (글자 x 비율). 원본 프로젝트에서 STATE.yaml 322 줄 = 31,032 토큰
# (Read 도구 보고, 2026-10-01) 으로 얻은 값이다. 한국어 본문 기준 — 다른 언어로 쓰면 한 번 재서 바꾼다.
TOKENS_PER_CHAR = 0.76

# deep save 를 하는 때. 한 문서에 합치지 않은 쪽지가 이만큼 쌓이면 그 문서만 한다.
# 쌓일수록 그 문서를 읽을 때 함께 읽을 쪽지가 늘어난다. 3 은 어림값이다 — 써 보고 바꾼다.
# 갈 문서가 아직 없는 결정·지식 (INDEX 의 new DEC, new doc) 도 이만큼 쌓이면 새 문서로 만든다.
NOTES_PER_DOC = 3
# fast save 는 HANDOFF·STATE 를 다듬지 않으므로 상한을 조금 넘을 수 있다. 상한의 이 배를 넘으면 그 파일을 deep save 한다.
OVER_RATIO = 1.2
# decisions/·knowledge/ 문서 하나의 알람. 넘은 문서는 다음 deep save 때 나눌지 본다 (stale 은 아니다).
DOC_CHARS = 8000
# -------------------------------------------------------------------------------

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEMORY = os.path.join(ROOT, "memory")
ROW = re.compile(r"^\|\s*`((?:decisions|knowledge|saved)/[^`]+)`\s*\|")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def ascii_(text):
    return text.encode("ascii", "backslashreplace").decode("ascii")


def documents(folder, skip=("README.md", "TEMPLATE.md")):
    found = []
    for base, _, names in os.walk(os.path.join(MEMORY, folder)):
        found += [os.path.relpath(os.path.join(base, n), MEMORY).replace(os.sep, "/")
                  for n in names if n.endswith(".md") and n not in skip]
    return sorted(found)


def start_files(due, fail):
    """시작 때 읽는 파일: CLAUDE.md 는 상한을 넘으면 OVER, memory 의 두 파일은 OVER_RATIO 까지 봐준다."""
    over = long_ = False
    total_lines = total_chars = 0
    print("# start-up reading: lines / cap, chars / cap")
    for rel, max_lines, max_chars in CAPS:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            fail.append(f"{rel} not found")
            continue
        text = read(path)
        lines, chars = text.count("\n"), len(text)
        ratio = max(lines / max_lines, chars / max_chars)
        mark = "OK  " if ratio <= 1 else "OVER"
        if ratio > 1:
            if not rel.startswith("memory/"):
                over = True
            elif ratio > OVER_RATIO:
                due.append(f"{rel} ({ratio:.0%} of its cap)")
            else:
                mark = "long"
                long_ = True
        total_lines += lines
        total_chars += chars
        print(f"  {mark} {rel:20s} {lines:4d} / {max_lines:3d} lines"
              f"  {chars:6,d} / {max_chars:6,d} chars  ~{chars * TOKENS_PER_CHAR / 1000:.1f}k tokens")
    print(f"  total {total_lines} lines, {total_chars:,} chars, ~{total_chars * TOKENS_PER_CHAR / 1000:.1f}k tokens")
    if long_:
        print(f"  long = a little over its cap, fine until {OVER_RATIO:.0%}: the next deep save of that file trims it")
    return over


def index(due, fail):
    """목차와 문서가 맞는지, 어느 문서에 합치지 않은 쪽지가 쌓였는지 본다."""
    path = os.path.join(MEMORY, "INDEX.md")
    docs, saved = documents("decisions") + documents("knowledge"), documents("saved", skip=())
    if not os.path.isfile(path):
        fail.append("memory/INDEX.md not found")
        return docs
    rows = {}
    for line in read(path).splitlines():
        m = ROW.match(line)
        if m:
            if m[1] in rows:
                fail.append(f"two rows in INDEX: {m[1]}")
            rows[m[1]] = line
    fail += [f"not in INDEX: {d}" for d in docs + saved if d not in rows]
    fail += [f"in INDEX but no such file: {r}" for r in rows if r not in docs + saved]
    stale = {r: line for r, line in rows.items()
             if not r.startswith("saved/") and re.search(r"\|\s*stale\b", line)}
    print(f"# index: {len(docs)} documents, {len(stale)} stale, {len(saved)} saved notes not merged yet")
    for r, line in sorted(stale.items()):
        since, notes = re.search(r"stale\s+(\d{4}-\d\d-\d\d)", line), set(re.findall(r"saved/[\w.\-]+", line))
        fail += [f"{r} points to a missing note: {n}" for n in sorted(notes) if n.rstrip(".") not in saved]
        print(f"  stale since {since[1] if since else 'unknown':10s}  {len(notes)} note(s)  {ascii_(r)}")
        if len(notes) >= NOTES_PER_DOC:
            due.append(f"memory/{r} ({len(notes)} notes)")
    for kind in ("new DEC", "new doc"):
        waiting = [r for r, line in rows.items() if r.startswith("saved/") and kind + ":" in line]
        if waiting:
            print(f"  {kind}: items without a document in {len(waiting)} note(s)")
        if len(waiting) >= NOTES_PER_DOC:
            due.append(f"{kind} ({len(waiting)} notes)")
    for name in ("HANDOFF.md", "STATE.yaml"):
        path = os.path.join(MEMORY, name)
        text = read(path) if os.path.isfile(path) else ""
        fail += [f"memory/{name} points to a missing note: {n}"
                 for n in sorted(set(re.findall(r"saved/[\w.\-]+\.md", text))) if n not in saved]
    return docs


def main():
    due, fail = [], []
    over = start_files(due, fail)

    notes = documents("buffer", skip=("TEMPLATE.md",))
    print(f"# buffers (work in progress): {', '.join(ascii_(n[7:]) for n in notes) or 'none'}")

    docs = index(due, fail)
    numbers = collections.Counter(re.match(r"decisions/(DEC-\d+)", d)[1] for d in docs if re.match(r"decisions/DEC-\d+", d))
    fail += [f"{n} is used by {c} files" for n, c in sorted(numbers.items()) if c > 1]
    for base, _, names in os.walk(MEMORY):
        for name in names:
            if name.endswith((".md", ".yaml")):
                text = read(os.path.join(base, name))
                if re.search(r"^(<{7}|>{7}) ", text, re.M):
                    fail.append(f"merge conflict marker in {os.path.relpath(os.path.join(base, name), ROOT)}")
    big = sorted(((len(read(os.path.join(MEMORY, d))), d) for d in docs), reverse=True)
    big = [(c, d) for c, d in big if c > DOC_CHARS]
    if big:
        print(f"# long documents (over {DOC_CHARS:,} chars, look for a split at their next deep save): {len(big)}")
        for c, d in big[:5]:
            print(f"  {c:6,d} chars  {ascii_(d)}")

    for f in fail:
        print("  FIX ", ascii_(f))
    if over:
        print(f"  CLAUDE.md is over its cap: move details to their canonical place (do not copy), then run again: {RUN_CMD}")
    for d in due:
        print("  DEEP SAVE DUE", ascii_(d))
    result = "FAIL" if fail else "OVER" if over else "DEEP SAVE DUE" if due else "OK"
    print("RESULT:", result)
    return 1 if fail or over else 0


if __name__ == "__main__":
    sys.exit(main())
