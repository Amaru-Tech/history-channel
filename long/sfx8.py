"""8-bit sound effects, synthesized (square waves and noise), mixed into one track."""
import numpy as np, wave

SR = 44100

def sq(f, d, vol=0.5, duty=0.5, decay=0.0):
    t = np.arange(int(SR * d)) / SR
    w = np.where((t * f) % 1.0 < duty, 1.0, -1.0) * vol
    if decay: w *= np.exp(-t * decay)
    a = int(SR * 0.004); w[:a] *= np.linspace(0, 1, a); w[-a:] *= np.linspace(1, 0, a)
    return w

def sweep(f0, f1, d, vol=0.5):
    t = np.arange(int(SR * d)) / SR; f = np.linspace(f0, f1, len(t)); ph = np.cumsum(f) / SR
    w = np.where(ph % 1.0 < 0.5, 1.0, -1.0) * vol * np.linspace(1, 0.2, len(t))
    return w

def noise(d, vol=0.3, decay=12):
    t = np.arange(int(SR * d)) / SR
    return (np.random.RandomState(1).uniform(-1, 1, len(t)) * vol * np.exp(-t * decay))

def seq(notes):
    return np.concatenate([sq(f, d, v, decay=dec) if f else np.zeros(int(SR * d)) for f, d, v, dec in notes])

N = dict(C4=262, E4=330, G4=392, C5=523, E5=659, G5=784, C6=1047, B5=988, E6=1319, A4=440, F4=349, D4=294, Eb4=311, Gb4=370, B3=247)

SFX = {
    "coin": seq([(N["B5"], 0.07, 0.35, 0), (N["E6"], 0.28, 0.35, 9)]),
    "hurt": np.concatenate([sweep(420, 90, 0.22, 0.45), noise(0.12, 0.25)]),
    "heal": seq([(N["C5"], 0.07, 0.3, 0), (N["E5"], 0.07, 0.3, 0), (N["G5"], 0.07, 0.3, 0), (N["C6"], 0.2, 0.3, 8)]),
    "level": seq([(N["C5"], 0.11, 0.3, 0), (N["E5"], 0.11, 0.3, 0), (N["G5"], 0.11, 0.3, 0), (N["C6"], 0.11, 0.3, 0),
                  (0, 0.05, 0, 0), (N["G5"], 0.09, 0.3, 0), (N["C6"], 0.6, 0.3, 3)]),
    "gameover": seq([(N["G4"], 0.3, 0.3, 0), (N["Eb4"], 0.3, 0.3, 0), (N["C4"], 0.3, 0.3, 0), (N["B3"], 1.1, 0.3, 2)]),
    "start": seq([(N["E5"], 0.08, 0.28, 0), (N["G5"], 0.08, 0.28, 0), (N["E6"], 0.25, 0.28, 8)]),
    "boom": noise(0.9, 0.55, 4.5),
}

def build(events, total, path):
    """events: list of (time_s, name). Writes a mono 16-bit wav of length total."""
    out = np.zeros(int(SR * total) + SR)
    for t, name in events:
        w = SFX[name]; i = int(t * SR); out[i:i + len(w)] += w[:len(out) - i]
    out = np.clip(out, -1, 1)[: int(SR * total)]
    with wave.open(path, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((out * 32767).astype("<i2").tobytes())
