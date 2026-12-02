# -*- coding: utf-8 -*-
# 성균관컨설팅 새 로고 파일 만들기(2026.12.02 밤): 받은 그림 네 장 → 배경 없는 로고 · 어두운 바탕용 로고 · 검색 · 파비콘용 마크 · 링크 미리보기 그림
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage
import os, json, hashlib
UP = '/mnt/user-data/uploads/'
OUT = '/home/claude/scratch/brand/out'; os.makedirs(OUT, exist_ok=True)

def clean_alpha(rgba, min_a=8, comp_max=40):
    a = rgba[..., 3].copy()
    a[a < min_a] = 0
    lab, n = ndimage.label(a > 0)
    if n:
        mx = ndimage.maximum(a, lab, index=np.arange(1, n + 1))
        kill = np.where(mx < comp_max)[0] + 1
        a[np.isin(lab, kill)] = 0
    out = rgba.copy(); out[..., 3] = a
    out[a == 0, :3] = 0
    return out

def bbox(a, thr=1):
    ys, xs = np.where(a >= thr); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1

def c2a(rgb, bg):   # 한 가지 바탕색을 빼서 알파로(바탕 위에 다시 놓으면 원래 그림과 같음)
    rgb = rgb.astype(float); bg = np.array(bg, float)
    hi = np.where(rgb > bg, (rgb - bg) / np.maximum(255 - bg, 1e-6), (bg - rgb) / np.maximum(bg, 1e-6))
    a = np.clip(hi.max(axis=2), 0, 1)
    with np.errstate(divide='ignore', invalid='ignore'):
        fg = (rgb - bg * (1 - a[..., None])) / np.where(a[..., None] > 0, a[..., None], 1)
    fg = np.clip(fg, 0, 255)
    return np.dstack([fg, a * 255]).round().astype(np.uint8)

def resize_rgba(im, size):   # 알파를 곱한 채로 줄여 가장자리 번짐 없게
    return im.convert('RGBa').resize(size, Image.LANCZOS).convert('RGBA')

def save(im, name, **kw):
    p = os.path.join(OUT, name); im.save(p, optimize=True, **kw); return p

# 1) 가로 로고(색) : 받은 투명 그림(7755834a) 정리 → 꼭 맞게 자름(여백 4px)
L = np.asarray(Image.open(UP + '7755834a-image.png').convert('RGBA'))
L = clean_alpha(L)
x0, y0, x1, y1 = bbox(L[..., 3], 8)
P = 4
L = L[y0 - P:y1 + P, x0 - P:x1 + P]
logo = Image.fromarray(L, 'RGBA')
print('logo master', logo.size)
save(logo, 'skkc-logo-master.png')
for h in (200, 120):
    w = round(logo.width * h / logo.height)
    save(resize_rgba(logo, (w, h)), 'skkc-logo-%d.png' % h)

# 2) 가로 로고(어두운 바탕용) : 검은 바탕 그림(20b3c23c)에서 검정을 빼서 투명으로, 위와 같은 자리로 자름
D = np.asarray(Image.open(UP + '20b3c23c-image.png').convert('RGB'))
D = c2a(D, (0, 0, 0)); D = clean_alpha(D)
dx0, dy0, dx1, dy1 = bbox(D[..., 3], 8)
D = D[dy0 - P:dy1 + P, dx0 - P:dx1 + P]
dark = Image.fromarray(D, 'RGBA'); print('dark master', dark.size)
save(dark, 'skkc-logo-dark-master.png')
w = round(dark.width * 200 / dark.height); save(resize_rgba(dark, (w, 200)), 'skkc-logo-dark-200.png')

# 3) 마크(집만) : 흰 바탕 그림(85515b86)에서 흰색을 빼서 투명으로
M = np.asarray(Image.open(UP + '85515b86-image.png').convert('RGB'))
bgc = np.median(np.concatenate([M[0], M[-1], M[:, 0], M[:, -1]]), axis=0)
M = c2a(np.minimum(M, 254).astype(float) + 1, (255, 255, 255)); M = clean_alpha(M, 6, 30)   # 바탕 254 를 255 로 올려 흰색으로 뺌(바탕보다 밝은 점이 불투명이 되지 않게)
mx0, my0, mx1, my1 = bbox(M[..., 3], 6)
M = M[my0:my1, mx0:mx1]
mark = Image.fromarray(M, 'RGBA'); print('mark', mark.size, 'bg', bgc)
save(mark, 'skkc-mark-master.png')

def square(img, S, pad, bg=None):   # 정사각형 가운데(가로가 긴 마크라 가로로 맞춤)
    inner = S - 2 * pad
    k = min(inner / img.width, inner / img.height)
    w, h = max(1, round(img.width * k)), max(1, round(img.height * k))
    m = resize_rgba(img, (w, h))
    can = Image.new('RGBA', (S, S), (0, 0, 0, 0) if bg is None else bg + (255,))
    can.alpha_composite(m, ((S - w) // 2, (S - h) // 2))
    return can

icons = {}
for S, pad in ((16, 0), (32, 1), (48, 2), (96, 4), (144, 6), (192, 8), (512, 22)):
    icons[S] = square(mark, S, pad)
    save(icons[S], 'skkc-icon-%d.png' % S)
import io, struct
def write_ico(path, imgs):   # 크기마다 PNG 를 그대로 담은 ICO(16 · 32 · 48)
    blobs = []
    for im in imgs:
        b = io.BytesIO(); im.save(b, 'PNG', optimize=True); blobs.append(b.getvalue())
    hdr = struct.pack('<HHH', 0, 1, len(imgs)); off = 6 + 16 * len(imgs); ent = b''
    for im, b in zip(imgs, blobs):
        ent += struct.pack('<BBBBHHII', im.width % 256, im.height % 256, 0, 0, 1, 32, len(b), off); off += len(b)
    open(path, 'wb').write(hdr + ent + b''.join(blobs))
write_ico(os.path.join(OUT, 'favicon.ico'), [icons[16], icons[32], icons[48]])
ico = Image.open(os.path.join(OUT, 'favicon.ico')); print('ico sizes', sorted(ico.info.get('sizes') or []), ico.size)
for S, pad in ((180, 18), (196, 20), (512, 52)):
    save(square(mark, S, pad, (255, 255, 255)).convert('RGB'), 'skkc-icon-%d-white.png' % S)

# 4) 링크 미리보기 그림 1200x630 두 가지(고를 것)
def og(bg_top, bg_bot, lockup, name, width_ratio=0.56):
    W, H = 1200, 630
    yy = np.linspace(0, 1, H)[:, None]
    top, bot = np.array(bg_top, float), np.array(bg_bot, float)
    grad = (top * (1 - yy) + bot * yy)[:, None, :].repeat(W, axis=1)
    can = Image.fromarray(grad.round().astype(np.uint8), 'RGB').convert('RGBA')
    w = round(W * width_ratio); h = round(lockup.height * w / lockup.width)
    lk = resize_rgba(lockup, (w, h))
    can.alpha_composite(lk, ((W - w) // 2, (H - h) // 2))
    save(can.convert('RGB'), name)
og((255, 255, 255), (243, 246, 250), logo, 'og-light.png')
og((11, 27, 51), (6, 16, 32), dark, 'og-dark.png')

man = {}
for f in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, f); b = open(p, 'rb').read()
    try: sz = Image.open(p).size
    except Exception: sz = None
    man[f] = {'bytes': len(b), 'size': sz, 'sha16': hashlib.sha256(b).hexdigest()[:16]}
json.dump(man, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
for k, v in man.items(): print(k, v)
