"""Load each short-episode script (engine + sprites + scenes) into its own namespace, without rendering."""
import os, sys
ENG = "/home/claude/history-channel/engine"
os.environ.setdefault("HC_DIR", ENG)
FILES = {1: "build4.py", 2: "build5.py", 3: "build_ep03.py", 4: "build_ep04.py", 5: "build_ep05.py"}
MARK = "# ---------------- render ----------------"
def load(n):
    p = f"{ENG}/{FILES[n]}"; src = open(p).read().rsplit(MARK, 1)[0]
    ns = {"__file__": p, "__name__": f"ep{n}"}
    argv = list(sys.argv); sys.argv = [p]; cwd = os.getcwd(); os.chdir(ENG)
    try: exec(compile(src, p, "exec"), ns)
    finally: sys.argv = argv; os.chdir(cwd)
    return ns
