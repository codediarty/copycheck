# -*- coding: utf-8 -*-
# 2026.12.02 21:28 대표 '성균관컨설팅 글자가 너무 붙어 있어 아주 살짝만 벌리고 영어도 좀 더 키워서'
# 받은 그림(래스터)에서 한글 여섯 글자를 글자 사이 빈칸 가운데에서 잘라 조금씩 벌리고,
# 영어 줄은 통째로 키운 뒤 글자마다 잘라 한글 줄 폭에 맞게 다시 놓음(왼쪽 · 오른쪽 끝 맞춤은 원래 로고와 같게).
from PIL import Image, ImageFilter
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


def rgba_resize(arr, size):
    return np.asarray(Image.fromarray(arr, 'RGBA').convert('RGBa').resize(size, Image.LANCZOS).convert('RGBA'))


def layout(arr, TX=700, thr=40):
    """글자 자리 찾기: 한글 줄 · 영어 줄의 세로 범위와 글자별 가로 범위"""
    a = arr[..., 3]
    T = a[:, TX:] > thr
    bands = runs1d(T.any(axis=1))
    assert len(bands) == 2, bands
    (ky0, ky1), (ey0, ey1) = bands
    kcols = [(c0 + TX, c1 + TX) for c0, c1 in runs1d(T[ky0:ky1].any(axis=0))]
    ecols = [(c0 + TX, c1 + TX) for c0, c1 in runs1d(T[ey0:ey1].any(axis=0))]
    assert len(kcols) == 6 and len(ecols) == 22, (len(kcols), len(ecols))
    return (ky0, ky1), (ey0, ey1), kcols, ecols


def respace(arr, dk=8, es=1.2, egap_ratio=None):
    H, W = arr.shape[:2]
    (ky0, ky1), (ey0, ey1), kc, ec = layout(arr)
    TX = 700
    split_y = (ky1 + ey0) // 2                      # 한글 줄과 영어 줄 사이 가운데
    # 한글: 빈칸 가운데에서 자르기
    kcut = [TX] + [(kc[i][1] + kc[i + 1][0]) // 2 for i in range(5)] + [W]
    k_left, k_right = kc[0][0], kc[-1][1]
    new_k_right = k_right + 5 * dk
    e_left_off = ec[0][0] - k_left                  # 원래 영어 줄 왼쪽 들여쓰기
    e_right_off = k_right - ec[-1][1]               # 원래 영어 줄 오른쪽 차이
    # 영어 줄을 통째로 키움(위아래 여백 조금 포함)
    eb0, eb1 = max(split_y, ey0 - 6), min(H, ey1 + 6)
    band = arr[eb0:eb1, TX:W]
    bw, bh = band.shape[1], band.shape[0]
    big = rgba_resize(np.ascontiguousarray(band), (round(bw * es), round(bh * es)))
    if es > 1.0:
        al = Image.fromarray(big[..., 3]).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
        big = big.copy(); big[..., 3] = np.asarray(al)
        big[big[..., 3] < 6] = 0
    # 키운 줄에서 글자 자리(원래 빈칸 가운데를 키운 자리로)
    ecut = [0] + [round(((ec[i][1] + ec[i + 1][0]) / 2 - TX) * es) for i in range(21)] + [big.shape[1]]
    glyphs = []
    for i in range(22):
        seg = big[:, ecut[i]:ecut[i + 1]]
        cols = np.where((seg[..., 3] > 10).any(axis=0))[0]
        g0, g1 = cols.min(), cols.max() + 1
        glyphs.append(seg[:, g0:g1])
    widths = [g.shape[1] for g in glyphs]
    # 원래 글자 사이(단어 사이 포함) 비율을 지키며 새 폭에 맞춤
    ogaps = [ec[i + 1][0] - ec[i][1] for i in range(21)]
    target_left = k_left + e_left_off
    target_right = new_k_right - e_right_off
    room = (target_right - target_left) - sum(widths)
    scale_g = room / sum(ogaps)
    # 새 그림 크기
    NW = W + 5 * dk + 8
    eh = big.shape[0]
    new_ey0 = round(ey0 - (ey1 - ey0) * (es - 1) * 0.35)   # 줄이 커진 만큼 일부는 위로(한글과 사이가 너무 벌어지지 않게)
    top_pad = 0
    new_eb0 = new_ey0 - round((ey0 - eb0) * es)
    NH = max(H, new_eb0 + eh + 4)
    out = np.zeros((NH, NW, 4), np.uint8)

    def paste(dst, src, x, y):
        h, w = src.shape[:2]
        reg = dst[y:y + h, x:x + w].astype(float)
        s = src.astype(float)
        sa = s[..., 3:4] / 255.0
        ra = reg[..., 3:4] / 255.0
        oa = sa + ra * (1 - sa)
        oc = np.where(oa > 0, (s[..., :3] * sa + reg[..., :3] * ra * (1 - sa)) / np.maximum(oa, 1e-6), 0)
        dst[y:y + h, x:x + w] = np.dstack([oc, oa * 255]).round().clip(0, 255).astype(np.uint8)

    # 마크 · 세로줄 그대로
    out[:H, :TX] = arr[:, :TX]
    # 한글 글자를 dk 씩 밀어 놓기(한글 줄 위쪽 행만)
    for i in range(6):
        seg = arr[:split_y, kcut[i]:kcut[i + 1]]
        paste(out, seg, kcut[i] + i * dk, 0)
    # 영어 글자 놓기
    x = target_left
    for i, g in enumerate(glyphs):
        paste(out, g, int(round(x)), new_eb0)
        x += widths[i] + (ogaps[i] * scale_g if i < 21 else 0)
    info = dict(size=(NW, NH), k_gap_before=[kc[i + 1][0] - kc[i][1] for i in range(5)], dk=dk, es=es,
                e_track_before=round(sum(ogaps[:11] + ogaps[12:]) / 20, 1), e_track_after=round(sum(ogaps[:11] + ogaps[12:]) / 20 * scale_g, 1),
                e_cap_before=ey1 - ey0, e_cap_after=round((ey1 - ey0) * es), kor_w=(k_right - k_left, new_k_right - k_left))
    # 오른쪽 · 아래 빈 곳 정리: 꼭 맞게 자르고 여백 4px
    a = out[..., 3]
    ys, xs = np.where(a > 8)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    P = 4
    pad = np.zeros((y1 - y0 + 2 * P, x1 - x0 + 2 * P, 4), np.uint8)
    pad[P:P + y1 - y0, P:P + x1 - x0] = out[y0:y1, x0:x1]
    return pad, info


if __name__ == '__main__':
    src, dst, dk, es = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
    arr = np.asarray(Image.open(src).convert('RGBA'))
    out, info = respace(arr, dk, es)
    Image.fromarray(out, 'RGBA').save(dst, optimize=True)
    print(json.dumps(info, ensure_ascii=False))
