"""session 시작 때 읽는 파일의 분량 상한 검사 (CLAUDE.md "Memory", .claude/agents/memory-curator.md).

    {{PYTHON_CMD}} scripts/check_memory_size.py

시작 때 읽는 것은 CLAUDE.md (자동으로 읽힌다), memory/HANDOFF.md, memory/STATE.yaml 이다.
상한을 넘으면 정본 (decisions/, knowledge/, 단계별 결과 문서) 으로 옮겨 맞춘다 — 복사하지 않는다.
출력은 ASCII 영어다 — 콘솔 인코딩과 문서 언어에 상관없이 같게 보이도록.
"""
import os
import sys

# ---- 설정 (프로젝트마다 바꿀 수 있다) -----------------------------------------
RUN_CMD = "{{PYTHON_CMD}} scripts/check_memory_size.py"   # 사람에게 보여 줄 실행 명령 (CLAUDE.md 와 같게)

# (프로젝트 루트 기준 경로, 줄 상한, 글자 상한).
# 기본값은 원본 프로젝트가 2026-10-01 에 정한 값이다. 시작 때 읽는 양이 1,083 줄·약 68k 토큰까지 커진 것을
# 204 줄·약 7.6k 토큰으로 줄이면서 둔 상한이다. 바꾸면 CLAUDE.md "Memory" 표, STATE·HANDOFF 첫 줄도 같이 고친다.
CAPS = [
    ("CLAUDE.md", 110, 5000),
    ("memory/HANDOFF.md", 120, 9000),
    ("memory/STATE.yaml", 80, 6500),
]

# 토큰 추정 비율 (글자 x 비율). 원본 프로젝트에서 STATE.yaml 322 줄 = 31,032 토큰
# (Read 도구 보고, 2026-10-01) 으로 얻은 값이다. 한국어 본문 기준 — 다른 언어로 쓰면 한 번 재서 바꾼다.
TOKENS_PER_CHAR = 0.76
# -------------------------------------------------------------------------------

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    over = missing = False
    total_lines = total_chars = 0
    print("# start-up reading: lines / cap, chars / cap")
    for rel, max_lines, max_chars in CAPS:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            missing = True
            print(f"  MISS {rel:20s} file not found")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        lines, chars = text.count("\n"), len(text)
        good = lines <= max_lines and chars <= max_chars
        over |= not good
        total_lines += lines
        total_chars += chars
        print(f"  {'OK  ' if good else 'OVER'} {rel:20s} {lines:4d} / {max_lines:3d} lines"
              f"  {chars:6,d} / {max_chars:6,d} chars  ~{chars * TOKENS_PER_CHAR / 1000:.1f}k tokens")
    print(f"  total {total_lines} lines, {total_chars:,} chars, ~{total_chars * TOKENS_PER_CHAR / 1000:.1f}k tokens")
    if over:
        print(f"  move details to their canonical place (do not copy), then run again: {RUN_CMD}")
    result = "FAIL" if missing else "OVER" if over else "OK"
    print("RESULT:", result)
    return 0 if result == "OK" else 1


if __name__ == "__main__":
    sys.exit(main())
