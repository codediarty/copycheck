# -*- coding: utf-8 -*-
# 로고 글자 색만 바꾸기(마크는 그대로): 한글 줄 · 영어 줄 · 세로줄 각각 새 색, 알파(가장자리)는 그대로
from PIL import Image
import numpy as np, sys, json
def runs1d(v):
    r, on = [], False
    for i, x in enumerate(v):
        if x and not on: s, on = i, True
        elif not x and on: r.append((s, i)); on = False
    if on: r.append((s, len(v)))
    return r
def hexrgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def recolor(arr, kor, eng, div):
    out = arr.copy(); a = arr[..., 3]
    cols = runs1d((a > 40).any(axis=0)); (e0, e1), (d0, d1) = cols[0], cols[1]; tx = cols[2][0]
    T = a[:, tx:] > 40; rows = runs1d(T.any(axis=1)); (k0, k1), (n0, n1) = rows[0], rows[1]
    split = (k1 + n0) // 2; xcut = (d1 + tx) // 2; dcut0 = (e1 + d0) // 2
    m = a > 0
    reg = np.zeros_like(m); reg[:split, xcut:] = True; out[m & reg, :3] = hexrgb(kor)
    reg = np.zeros_like(m); reg[split:, xcut:] = True; out[m & reg, :3] = hexrgb(eng)
    if div:
        reg = np.zeros_like(m); reg[:, dcut0:xcut] = True; out[m & reg, :3] = hexrgb(div)
    return out
if __name__ == '__main__':
    src, dst, kor, eng, div = sys.argv[1:6]
    arr = np.asarray(Image.open(src).convert('RGBA'))
    Image.fromarray(recolor(arr, kor, eng, div if div != '-' else None), 'RGBA').save(dst, optimize=True)
