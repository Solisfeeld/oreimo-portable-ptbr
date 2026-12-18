#!/usr/bin/env python3
"""Fase 13 (somente leitura): evidência acústica para o gênero do 店員 de _FAYA_0028A (decisão N1).

Mede, em quadros sonoros (voiced) de 40 ms:
  * F0 (frequência fundamental) por autocorrelação normalizada (60–600 Hz);
  * formantes F1–F3 por LPC (ordem 12, sinal reamostrado a 10 kHz, pré-ênfase), média nos quadros sonoros.
Os formantes dependem do comprimento do trato vocal e são um indicador INDEPENDENTE da altura (F0): vozes femininas
adultas têm F1–F3 ~15–20 % mais altos que as masculinas (Peterson & Barney 1952; Hillenbrand et al. 1995).
Referências nos mesmos arquivos de conferência: Kyousuke (masculino) e Kirino (feminina) de _BKIR_0083T.
Saída: impressão + _trabalho/analise_voz_tenin.json
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

D = Path("/home/mike/Documentos/Oreimo/build/audio_conferencia")
F13 = Path(__file__).resolve().parents[1]
ARQS = {"店員 @54": "FAYA_0028A_054_tenin.wav", "店員 @56": "FAYA_0028A_056_tenin.wav",
        "店員 @61": "FAYA_0028A_061_tenin.wav", "店員 @73": "FAYA_0028A_073_tenin.wav",
        "Kyousuke (ref. masc.) @52": "BKIR_0083T_052_kyousuke_naa.wav",
        "Kyousuke (ref. masc.) @89": "BKIR_0083T_089_kyousuke_nee.wav",
        "Kirino (ref. fem.) @68": "BKIR_0083T_068_kirino.wav", "Kirino (ref. fem.) @93": "BKIR_0083T_093_kirino.wav"}


def ler(p):
    with wave.open(str(p)) as w:
        sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        x = np.frombuffer(w.readframes(n), dtype={2: np.int16, 4: np.int32}[sw]).astype(float)
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x / (np.abs(x).max() or 1), sr


def reamostrar(x, sr, alvo):
    t = np.arange(0, len(x) / sr, 1 / alvo)
    return np.interp(t, np.arange(len(x)) / sr, x)


def f0_quadro(q, sr):
    q = q - q.mean()
    ac = np.correlate(q, q, "full")[len(q) - 1:]
    if ac[0] <= 0:
        return None
    ac = ac / ac[0]
    lo, hi = int(sr / 600), int(sr / 60)
    k = lo + int(np.argmax(ac[lo:hi]))
    return sr / k if ac[k] > 0.5 else None


def lpc(q, ordem):
    r = np.correlate(q, q, "full")[len(q) - 1:len(q) + ordem]
    a, e = np.zeros(ordem + 1), r[0]
    a[0] = 1
    for i in range(1, ordem + 1):
        k = -(r[i] + np.dot(a[1:i], r[i - 1:0:-1])) / e
        a[1:i] = a[1:i] + k * a[i - 1:0:-1]
        a[i] = k
        e *= 1 - k * k
    return a


def formantes(q, sr):
    q = np.append(q[0], q[1:] - 0.63 * q[:-1]) * np.hamming(len(q))
    raizes = [z for z in np.roots(lpc(q, 12)) if np.imag(z) > 0]
    fr = sorted(np.angle(raizes) * sr / (2 * np.pi))
    bw = [-0.5 * sr / np.pi * np.log(abs(z)) for z in raizes]
    f = [x for x, b in sorted(zip(np.angle(raizes) * sr / (2 * np.pi), bw)) if 200 < x < 4500 and b < 400]
    return f[:3] if len(f) >= 3 else None


def analisar(p):
    x, sr = ler(p)
    x10 = reamostrar(x, sr, 10000)
    f0s, fms = [], []
    n = int(0.04 * sr)
    for i in range(0, len(x) - n, n // 2):
        q = x[i:i + n]
        if np.sqrt(np.mean(q ** 2)) < 0.03:
            continue
        f0 = f0_quadro(q, sr)
        if f0:
            f0s.append(f0)
            j = int(i / sr * 10000)
            fm = formantes(x10[j:j + 400], 10000)
            if fm:
                fms.append(fm)
    fms = np.array(fms) if fms else np.zeros((0, 3))
    return {"quadros_sonoros": len(f0s), "F0_mediana_Hz": round(float(np.median(f0s)), 1) if f0s else None,
            "F0_p10_p90_Hz": [round(float(np.percentile(f0s, 10)), 1), round(float(np.percentile(f0s, 90)), 1)] if f0s else None,
            "F1_F2_F3_medias_Hz": [round(float(v)) for v in fms.mean(axis=0)] if len(fms) else None,
            "quadros_formantes": int(len(fms))}


def main():
    res = {k: analisar(D / v) for k, v in ARQS.items()}
    for k, v in res.items():
        print(f"{k:28s} F0 med {v['F0_mediana_Hz']} (p10–p90 {v['F0_p10_p90_Hz']}) | F1–F3 {v['F1_F2_F3_medias_Hz']} "
              f"| quadros {v['quadros_sonoros']}/{v['quadros_formantes']}")
    (F13 / "_trabalho/analise_voz_tenin.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()


def f0_cepstro(p):
    """2º método, independente: F0 pelo pico do cepstro real (espaçamento dos harmônicos), 60–600 Hz."""
    x, sr = ler(p)
    n = int(0.04 * sr)
    out = []
    for i in range(0, len(x) - n, n // 2):
        q = x[i:i + n]
        if np.sqrt(np.mean(q ** 2)) < 0.03:
            continue
        esp = np.log(np.abs(np.fft.rfft(q * np.hanning(len(q)), 4096)) + 1e-9)
        cep = np.abs(np.fft.irfft(esp))
        lo, hi = int(sr / 600), int(sr / 60)
        k = lo + int(np.argmax(cep[lo:hi]))
        out.append(sr / k)
    return round(float(np.median(out)), 1) if out else None


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "cepstro":
    res = json.loads((F13 / "_trabalho/analise_voz_tenin.json").read_text(encoding="utf-8"))
    for k, v in ARQS.items():
        res[k]["F0_cepstro_mediana_Hz"] = f0_cepstro(D / v)
        print(f"{k:28s} F0 autocorrelação {res[k]['F0_mediana_Hz']} | F0 cepstro {res[k]['F0_cepstro_mediana_Hz']}")
    (F13 / "_trabalho/analise_voz_tenin.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
