#!/usr/bin/env python3
"""Non-musical SFX for the v3 games (no music, no voice, 0 credits).
usage: v3_sfx.py <build_dir> <repo_vo_v2_dir>   reads out/<mode>_<lang>.json + _v.mp4, writes DEAUTO_<lang>_<mode>.mp4"""
import sys, json, wave, subprocess, numpy as np
SR = 44100
B, OUT = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)

def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += a[i] * (v - acc); y[i] = acc
    return y

def sfx(kind, dur):
    if kind == 'tick':
        n = int(SR * 0.05); t = np.arange(n) / SR
        return 0.5 * np.diff(rng.standard_normal(n + 1)) * np.exp(-t * 140) * 0.7
    if kind == 'pop':
        n = int(SR * 0.16); t = np.arange(n) / SR
        f = 320 + 520 * np.exp(-t * 30)
        return 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28)
    if kind == 'thud':
        n = int(SR * 0.35); t = np.arange(n) / SR
        body = np.sin(2 * np.pi * np.cumsum(45 + 70 * np.exp(-t * 18)) / SR) * np.exp(-t * 11)
        hit = lowpass(rng.standard_normal(n), np.full(n, 0.12)) * np.exp(-t * 30)
        return 0.8 * body + 0.9 * hit
    if kind == 'whoosh':
        n = int(SR * dur); u = np.linspace(0, 1, n)
        x = lowpass(rng.standard_normal(n), 0.015 + 0.22 * np.sin(np.pi * u) ** 2)
        return 0.9 * x * np.sin(np.pi * u) ** 2
    if kind == 'rise':
        n = int(SR * dur); u = np.linspace(0, 1, n)
        x = lowpass(rng.standard_normal(n), 0.008 + 0.12 * u ** 2)
        flutter = 0.65 + 0.35 * np.sin(2 * np.pi * np.cumsum(5 + 22 * u) / SR)   # tyre-like flutter, noise only
        env = np.minimum(1, u * 6) * np.minimum(1, (1 - u) * 12) * (0.3 + 0.7 * u)
        return 0.9 * x * flutter * env
    raise ValueError(kind)

for mode in ['fit', 'wall', 'wagon', 'cafe', 'nut', 'cups']:
    for lang in ['ar', 'en']:
        info = json.load(open(f'{B}/out/{mode}_{lang}.json'))
        total = int(SR * info['N'] / 30)
        a = np.zeros(total)
        for ev in info['SFX']:
            t, kind = ev[0], ev[1]; dur = ev[2] if len(ev) > 2 else 0.6
            s = sfx(kind, dur); i = int(t * SR); j = min(total, i + len(s))
            if j > i: a[i:j] += s[:j - i]
        peak = np.max(np.abs(a)) or 1
        a = np.clip(a / peak * 0.7, -1, 1)
        wav = f'{B}/out/{mode}_{lang}.wav'
        with wave.open(wav, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype('<i2').tobytes())
        dst = f'{OUT}/DEAUTO_{lang}_{mode}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{B}/out/{mode}_{lang}_v.mp4', '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', dst], check=True)
        print(dst, round(info['N'] / 30, 1), 's', len(info['SFX']), 'sfx')
