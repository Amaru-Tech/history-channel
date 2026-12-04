"""Split each ElevenLabs scene file (el/colon_sNN.mp3) into per-line wavs (el/lines/sNN_L.wav).
Cut points: silences chosen by DP closest to boundaries expected from character proportions."""
import re, subprocess, os, json, sys
from drama01 import SCRIPT

os.makedirs("el/lines", exist_ok=True)

def silences(f, db=-38, d=0.35):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", f, "-af", f"silencedetect=noise={db}dB:d={d}", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(st, en))

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

def clean(s):
    return re.sub(r"\[[^\]]*\]", "", s).strip()

OVR = {32: [(7.56, 9.32), (14.92, 16.31), (19.25, 20.57), (25.31, 26.3)]}
only = [int(a) for a in sys.argv[1:]]
report = {}
for si in sorted(SCRIPT):
    if only and si not in only: continue
    f = f"el/colon_s{si:02d}.mp3"; D = dur(f); lines = SCRIPT[si]; n = len(lines)
    w = [len(clean(sp)) + 12 for sp, _ in lines]  # +12 chars ~ the long pause between lines
    tot = sum(w); exp = [D * sum(w[:k + 1]) / tot for k in range(n - 1)]
    sil = [(a, b) for a, b in silences(f) if a > 0.3 and b < D - 0.3]
    cuts = []
    if n > 1:
        m = len(sil); INF = 1e9
        # dp[k][j]: best cost assigning boundary k to silence j
        cost = lambda k, j: abs((sil[j][0] + sil[j][1]) / 2 - exp[k]) - 2.0 * (sil[j][1] - sil[j][0])
        dp = [[INF] * m for _ in range(n - 1)]; bk = [[-1] * m for _ in range(n - 1)]
        for j in range(m): dp[0][j] = cost(0, j)
        for k in range(1, n - 1):
            best, bj = INF, -1
            for j in range(m):
                if j > 0 and dp[k - 1][j - 1] < best: best, bj = dp[k - 1][j - 1], j - 1
                if bj >= 0: dp[k][j] = best + cost(k, j); bk[k][j] = bj
        j = min(range(m), key=lambda j: dp[n - 2][j]); path = [j]
        for k in range(n - 2, 0, -1): j = bk[k][j]; path.append(j)
        path.reverse(); cuts = [sil[j] for j in path]
    if si in OVR: cuts = OVR[si]
    seg = [0.0] + [(a + b) / 2 for a, b in cuts] + [D]
    out = []
    for li in range(n):
        o = f"el/lines/s{si:02d}_{li}.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-ss", f"{seg[li]:.3f}", "-to", f"{seg[li + 1]:.3f}",
                        "-af", "aresample=44100,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse",
                        "-ac", "1", o], check=True)
        out.append(round(dur(o), 2))
    ratio = [round(o / (D * x / tot), 2) for o, x in zip(out, w)]
    report[si] = dict(D=round(D, 1), lines=out, ratio=ratio, sil=len(sil))
    flag = " <<" if any(r < 0.6 or r > 1.5 for r in ratio) else ""
    print(si, report[si]["D"], out, ratio, flag)
if not only: json.dump(report, open("el/split_report.json", "w"))
