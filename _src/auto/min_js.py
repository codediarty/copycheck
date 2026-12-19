# -*- coding: utf-8 -*-
"""손님에게 내려가는 스크립트 줄이기(주석 · 안쪽 이름). 동작은 그대로.
   kc2.js(카피클린) · auto.js(형제 네 곳)를 만든 뒤에 돌림: python3 _src/auto/min_js.py"""
import os, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
CODE = os.path.dirname(REPO)
T = os.environ.get("TERSER") or shutil.which("terser") or "/home/claude/work/kcui1219/tools/node_modules/.bin/terser"
CMD = [T] if os.path.exists(T) else ["npx", "--yes", "terser@5"]
KC_SRC = os.path.join(REPO, "_src", "skkc", "src", "kc", "kc-check.js")
KC_OUT = [os.path.join(REPO, "docs", "assets", "kc2.js"), os.path.join(REPO, "docs", "demo", "skkc", "kc2.js")]
for f in KC_OUT:
    shutil.copyfile(KC_SRC, f)          # 카피클린 kc2.js 는 kc-check.js 그대로 복사한 뒤 줄임
FILES = KC_OUT + [os.path.join(REPO, "docs", "assets", "kc-check.js"), os.path.join(REPO, "docs", "demo", "skkc", "kc-check.js")] + \
        [os.path.join(CODE, r, "docs", "assets", "auto.js") for r in ("copycheck", "humani", "aihuman", "humanizing")]
for f in FILES:
    if not os.path.exists(f):
        continue
    src = open(f, encoding="utf-8").read()
    if src.count("\n") * 3000 < len(src):     # 이미 줄인 파일은 다시 줄이지 않음(한 번만)
        print(os.path.relpath(f, CODE), "이미 줄임", len(src))
        continue
    out = subprocess.run(CMD + [f, "-c", "-m", "--comments", "false"], capture_output=True, text=True, check=True).stdout
    assert len(out) > 1000
    open(f, "w", encoding="utf-8", newline="").write(out)
    subprocess.run(["node", "--check", f], check=True)
    print(os.path.relpath(f, CODE), len(src), "->", len(out))
