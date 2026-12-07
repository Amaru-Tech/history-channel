"""Load the episode 13 namespace (all short-episode sprites, maps, music, tts) without rendering."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault("HC_DIR", D)
def load():
    p = f"{D}/build_ep13.py"; src = open(p).read().rsplit("# ---------------- render ----------------", 1)[0]
    ns = {"__file__": p, "__name__": "ep13"}; argv = list(sys.argv); sys.argv = [p]
    try: exec(compile(src, p, "exec"), ns)
    finally: sys.argv = argv
    return ns
