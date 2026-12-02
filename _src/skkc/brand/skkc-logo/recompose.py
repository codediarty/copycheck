# -*- coding: utf-8 -*-
# 2026.12.02 21:37 대표 '로고 사이즈가 좀 커서 줄여줘, 비율이 안 맞는다, 한글 성균관컨설팅 크기는 살짝 키우고'
# A 안 큰 판에서 집 마크만 m 배로 줄이고(글자 · 세로줄은 그대로), 마크를 세로줄 가운데에 맞춰 다시 놓음.
# 그러면 같은 높이로 놓았을 때 한글이 커지고, 사이트에서는 전체 높이를 줄여도 한글이 지금보다 살짝 큼.
from PIL import Image
import numpy as np
import sys, json


def runs1d(v):
    r, on = [], False
    for i, x in enumerate(v):
        if x and not on:
            s, on = i, True
        elif not x and on:
            r.append((s, i)); on = False
    if on:
        r.append((s, len(v)))
    return r


def recompose(arr, m):
    a = arr[..., 3]
    H, W = a.shape
    cols = runs1d((a > 40).any(axis=0))
    (e0, e1), (d0, d1) = cols[0], cols[1]
    # 마크: 세로줄 앞까지(가장자리 흐린 점 포함)
    cut = (e1 + d0) // 2
    em = arr[:, :cut]
    ys, xs = np.where(em[..., 3] > 0)
    em = em[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    eh, ew = em.shape[:2]
    nh, nw = round(eh * m), round(ew * m)
    em_s = np.asarray(Image.fromarray(np.ascontiguousarray(em), 'RGBA').convert('RGBa').resize((nw, nh), Image.LANCZOS).convert('RGBA'))
    # 세로줄 + 글자(오른쪽 부분)는 그대로
    right = arr[:, cut:]
    ry, rx = np.where(right[..., 3] > 0)
    right = right[:, rx.min():rx.max() + 1]
    r_off = cut + rx.min()                      # 원래 그림에서 오른쪽 부분이 시작한 x
    dy = np.where((a[:, d0:d1] > 40).any(axis=1))[0]
    div_c = (dy.min() + dy.max() + 1) / 2       # 세로줄 가운데 높이
    em_c_orig = (ys.min() + ys.max() + 1) / 2
    gap_orig = d0 - e1                          # 마크 오른쪽 끝 ~ 세로줄
    gap = gap_orig * (1 + m) / 2
    # 새 자리(원래 좌표계 그대로 쓰고 나중에 꼭 맞게 자름)
    em_top = round(div_c + (em_c_orig - div_c) * m - nh / 2)
    em_left = 0
    right_left = em_left + nw + round(gap) - (d0 - r_off)     # 세로줄 왼쪽 끝이 마크 오른쪽 + gap 에 오게
    top = min(em_top, 0)
    CW = right_left + right.shape[1] + 2
    CH = max(H, em_top + nh) - top
    out = np.zeros((CH, CW, 4), np.uint8)

    def paste(src, x, y):
        h, w = src.shape[:2]
        reg = out[y:y + h, x:x + w].astype(float); s = src.astype(float)
        sa = s[..., 3:4] / 255.0; ra = reg[..., 3:4] / 255.0
        oa = sa + ra * (1 - sa)
        oc = np.where(oa > 0, (s[..., :3] * sa + reg[..., :3] * ra * (1 - sa)) / np.maximum(oa, 1e-6), 0)
        out[y:y + h, x:x + w] = np.dstack([oc, oa * 255]).round().clip(0, 255).astype(np.uint8)

    paste(em_s, em_left, em_top - top)
    paste(right, right_left, -top)
    al = out[..., 3]
    yy, xx = np.where(al > 8)
    x0, y0, x1, y1 = xx.min(), yy.min(), xx.max() + 1, yy.max() + 1
    P = 4
    res = np.zeros((y1 - y0 + 2 * P, x1 - x0 + 2 * P, 4), np.uint8)
    res[P:P + y1 - y0, P:P + x1 - x0] = out[y0:y1, x0:x1]
    # 한글 높이(글자 줄) 재기
    T = res[..., 3][:, round(res.shape[1] * 0.45):] > 40
    rows = runs1d(T.any(axis=1))
    kor_h = rows[0][1] - rows[0][0]
    return res, dict(m=m, size=(res.shape[1], res.shape[0]), kor_h=kor_h, kor_ratio=round(kor_h / res.shape[0], 4),
                     emblem=(nw, nh), gap=round(gap, 1))


if __name__ == '__main__':
    src, dst, m = sys.argv[1], sys.argv[2], float(sys.argv[3])
    res, info = recompose(np.asarray(Image.open(src).convert('RGBA')), m)
    Image.fromarray(res, 'RGBA').save(dst, optimize=True)
    print(json.dumps(info))
