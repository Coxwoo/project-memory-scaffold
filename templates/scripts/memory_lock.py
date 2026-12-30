"""공용 기억에 쓰는 save 를 한 번에 하나로 만든다 (.claude/agents/memory-curator.md "Writing to Shared Memory").

    {{PYTHON_CMD}} scripts/memory_lock.py acquire <작업>   # 잡힐 때까지 기다린다. BUSY 면 다시 부른다
    {{PYTHON_CMD}} scripts/memory_lock.py release <작업>
    {{PYTHON_CMD}} scripts/memory_lock.py status

쓰기 직전에 잡고 쓰자마자 놓는다. 같은 폴더에서 도는 session 끼리만 통한다 — worktree 는 폴더가 달라 저마다 잠근다 (합칠 때 git 이 본다).
출력은 ASCII 영어다.
"""
import os
import sys
import time

LOCK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "memory", ".save.lock")
WAIT_S = 90        # 한 번 부를 때 기다리는 시간. agent 의 명령 제한 시간보다 짧게 둔다
ABANDONED_S = 600  # 이보다 오래된 잠금은 주인이 죽은 것으로 보고 가져온다


def holder():
    """(누구, 몇 초째) — 잠기지 않았으면 None."""
    try:
        with open(LOCK, encoding="utf-8") as f:
            return f.read().strip() or "unknown", time.time() - os.stat(LOCK).st_mtime
    except (FileNotFoundError, PermissionError):
        return None


def acquire(name):
    end = time.time() + WAIT_S
    while True:
        try:
            fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(name)
            print("LOCKED by", name)
            return 0
        except (FileExistsError, PermissionError):
            pass
        held = holder()
        if held and held[0] == name and held[1] <= ABANDONED_S:
            print(f"SAME NAME: {name} was locked {held[1]:.0f} s ago. If you did it, go on and release it. If not, wait.")
            return 3
        if held and held[1] > ABANDONED_S:
            try:
                os.replace(LOCK, LOCK + ".abandoned")   # 둘이 함께 가져오려 해도 하나만 성공한다
                os.remove(LOCK + ".abandoned")
                print(f"took over a lock that {held[0]} left {held[1]:.0f} s ago")
            except OSError:
                pass
            continue
        if time.time() > end:
            who = f"{held[0]} for {held[1]:.0f} s" if held else "someone"
            print(f"BUSY: held by {who}. Run the same command again.")
            return 2
        time.sleep(0.5)


def release(name):
    held = holder()
    if not held:
        print("not locked")
        return 0
    if held[0] != name:
        print(f"NOT YOURS: held by {held[0]}")
        return 1
    os.remove(LOCK)
    print("RELEASED by", name)
    return 0


def main(args):
    if args == ["status"]:
        held = holder()
        print(f"held by {held[0]} for {held[1]:.0f} s" if held else "not locked")
        return 0
    if len(args) == 2 and args[0] in ("acquire", "release"):
        name = args[1].encode("ascii", "backslashreplace").decode("ascii")
        return acquire(name) if args[0] == "acquire" else release(name)
    print("usage: memory_lock.py acquire <task> | release <task> | status")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
