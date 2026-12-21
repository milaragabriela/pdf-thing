"""Compose an original, loopable dark-fantasy ambience and save it as MP3.

Everything here is synthesized from scratch (sine waves), so there is no copyrighted material.
Usage: python compose.py OUT.mp3
"""
import math
import random
import sys
from array import array

import lameenc

RATE = 44100
BPM = 64
BEAT = 60 / BPM
BARS = 12
LENGTH = BARS * 4 * BEAT  # ~45 s
N = int(LENGTH * RATE)
TAU = 2 * math.pi

left = array('d', bytes(8 * N))
right = array('d', bytes(8 * N))


def hz(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def add(buf_l, buf_r, start, samples, pan=0.0):
    """Mix mono samples into the stereo buffers at a start time (seconds)."""
    i0 = int(start * RATE)
    gl = math.cos((pan + 1) * math.pi / 4)
    gr = math.sin((pan + 1) * math.pi / 4)
    for k, v in enumerate(samples):
        i = (i0 + k) % N  # wrap around so the tail of the loop feeds its start
        buf_l[i] += v * gl
        buf_r[i] += v * gr


# 1. Drone: D2 + A2, a few soft harmonics, slowly breathing.
for n in range(N):
    t = n / RATE
    breathe = 0.75 + 0.25 * math.sin(TAU * t / (LENGTH / 3))  # 3 swells per loop, seamless
    v = 0.0
    for f, amp in ((hz(38), 0.16), (hz(45), 0.10), (hz(50), 0.05)):
        v += amp * (math.sin(TAU * f * t) + 0.35 * math.sin(TAU * 2 * f * t) + 0.12 * math.sin(TAU * 3 * f * t))
    v *= breathe
    left[n] += v
    right[n] += v * 0.96


# 2. War drum: a low, pitch-dropping thump on beats 1 and 3, with an accent every other bar.
def drum(strength):
    dur = 1.6
    out = []
    phase = 0.0
    rnd = random.Random(4)
    for k in range(int(dur * RATE)):
        t = k / RATE
        f = 48 + 60 * math.exp(-t * 18)
        phase += TAU * f / RATE
        body = math.sin(phase) * math.exp(-t * 3.2)
        skin = (rnd.random() * 2 - 1) * math.exp(-t * 40) * 0.25
        out.append(strength * (body + skin))
    return out


hit_hard, hit_soft = drum(0.55), drum(0.3)
for bar in range(BARS):
    add(left, right, bar * 4 * BEAT, hit_hard if bar % 2 == 0 else hit_soft, pan=-0.1)
    add(left, right, (bar * 4 + 2) * BEAT, hit_soft, pan=0.1)
    if bar % 4 == 3:  # a roll into the next phrase
        add(left, right, (bar * 4 + 3) * BEAT, hit_soft, pan=0)
        add(left, right, (bar * 4 + 3.5) * BEAT, hit_soft, pan=0)


# 3. Choir-like melody: soft attack, vibrato, a couple of detuned voices.
def voice(midi, dur, amp):
    f = hz(midi)
    out = []
    attack, release = 0.6, 1.2
    total = dur + release
    for k in range(int(total * RATE)):
        t = k / RATE
        env = min(1.0, t / attack)
        if t > dur:
            env *= max(0.0, 1 - (t - dur) / release)
        vib = 1 + 0.004 * math.sin(TAU * 5.2 * t)
        v = 0.0
        for det in (-0.12, 0.0, 0.13):  # three slightly detuned singers
            ff = f * vib * 2 ** (det / 12)
            v += math.sin(TAU * ff * t) + 0.25 * math.sin(TAU * 2 * ff * t) + 0.08 * math.sin(TAU * 3 * ff * t)
        out.append(amp * env * v / 3)
    return out


# (midi note, beats) in D minor; 48 beats = 12 bars
melody = [
    (62, 4), (65, 4), (64, 2), (60, 2), (62, 4),
    (57, 4), (58, 4), (57, 2), (55, 2), (57, 4),
    (62, 4), (69, 4), (67, 2), (65, 2), (64, 4),
]
assert sum(b for _, b in melody) == BARS * 4, sum(b for _, b in melody)
pos = 0.0
for note, beats in melody:
    dur = beats * BEAT
    add(left, right, pos, voice(note, dur * 0.95, 0.16), pan=-0.25)
    add(left, right, pos + 0.03, voice(note - 12, dur * 0.95, 0.07), pan=0.3)  # low octave double
    pos += dur


# Normalise, soft-clip, and encode.
peak = max(max(abs(x) for x in left), max(abs(x) for x in right))
gain = 0.89 / peak
pcm = array('h')
for a, b in zip(left, right):
    pcm.append(int(32767 * math.tanh(a * gain)))
    pcm.append(int(32767 * math.tanh(b * gain)))

enc = lameenc.Encoder()
enc.set_bit_rate(128)
enc.set_in_sample_rate(RATE)
enc.set_channels(2)
enc.set_quality(2)
mp3 = enc.encode(pcm.tobytes()) + enc.flush()
with open(sys.argv[1], 'wb') as f:
    f.write(mp3)
print(f'{LENGTH:.1f}s, {len(mp3) / 1024:.0f} KiB')
