"""Tests for scripts/kami/vectorize.py: palette mapping and SVG finishing."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "kami"))
import vectorize  # noqa: E402

P = vectorize.COLORS
POT_TONES = {vectorize.COLORS[i] for i in vectorize.POT_RAMP}
ORANGE_POT = (232, 132, 60)
LIGHT_STRIPE = (247, 170, 105)
BLUSH = (240, 112, 100)
TOMATO = (224, 48, 32)
SIGN_ORANGE = (237, 110, 10)


def _canvas():
    img = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def _at(cls, x, y):
    return P[cls[y, x]] if cls[y, x] < len(P) else None


def test_orange_pot_becomes_terracotta_and_keeps_its_stripe():
    img, d = _canvas()
    d.rectangle([40, 60, 160, 180], fill=ORANGE_POT + (255,))
    d.rectangle([40, 110, 160, 125], fill=LIGHT_STRIPE + (255,))
    cls = vectorize.classify(np.array(img))
    assert _at(cls, 100, 80) == vectorize.POT
    stripe = _at(cls, 100, 117)
    assert stripe in POT_TONES
    assert vectorize.PAL_LAB[P.index(stripe), 0] > vectorize.PAL_LAB[P.index(vectorize.POT), 0]


def test_blush_on_the_pot_is_painted_over():
    img, d = _canvas()
    d.rectangle([40, 60, 160, 180], fill=ORANGE_POT + (255,))
    d.ellipse([60, 120, 75, 130], fill=BLUSH + (255,))
    cls = vectorize.classify(np.array(img))
    assert _at(cls, 67, 125) == vectorize.POT


def test_red_and_orange_props_away_from_the_pot_keep_their_colour():
    img, d = _canvas()
    d.rectangle([20, 60, 110, 180], fill=ORANGE_POT + (255,))
    d.ellipse([150, 20, 180, 50], fill=TOMATO + (255,))
    d.rectangle([150, 120, 158, 128], fill=SIGN_ORANGE + (255,))
    cls = vectorize.classify(np.array(img))
    assert _at(cls, 165, 35) == "#d32f2f"
    assert _at(cls, 154, 124) not in POT_TONES


def test_dark_pupils_become_black_and_dark_green_becomes_outline():
    img, d = _canvas()
    d.rectangle([0, 0, 40, 40], fill=(40, 28, 20, 255))
    d.rectangle([60, 0, 100, 40], fill=(20, 60, 30, 255))
    cls = vectorize.classify(np.array(img))
    assert _at(cls, 20, 20) == "#000000"
    assert _at(cls, 80, 20) == "#1b5e20"


def test_transparent_pixels_stay_transparent():
    img, _ = _canvas()
    assert vectorize.classify(np.array(img))[5, 5] == len(P)


def test_cut_background_removes_only_the_border_connected_ground():
    img = Image.new("RGBA", (60, 60), (250, 250, 250, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([15, 15, 45, 45], fill=(27, 94, 32, 255))
    d.rectangle([25, 25, 35, 35], fill=(250, 250, 250, 255))  # white inside the figure
    a = np.array(vectorize.cut_background(img))
    assert a[2, 2, 3] == 0
    assert a[20, 20, 3] == 255
    assert a[30, 30, 3] == 255


def test_finish_sets_a_viewbox_and_snaps_fills_to_the_palette():
    svg = ('<?xml version="1.0"?>\n<!-- Generator: x -->\n<svg version="1.1" width="512" height="512">'
           '<path fill="#8E6F62" d="M0 0"/></svg>')
    out = vectorize.finish(svg, 1024, 1024, 512, 512)
    assert 'viewBox="0 0 1024 1024"' in out
    assert 'width="512" height="512"' in out
    assert 'fill="#8d6e63"' in out
    assert "Generator" not in out


def test_vectorize_writes_a_lean_palette_svg(tmp_path):
    img, d = _canvas()
    d.rectangle([40, 60, 160, 180], fill=ORANGE_POT + (255,), outline=(27, 94, 32, 255), width=6)
    src = tmp_path / "pot.png"
    img.save(src)
    r = vectorize.vectorize(src, tmp_path / "pot.svg", width=200)
    text = (tmp_path / "pot.svg").read_text()
    fills = set(text.split('fill="')[i][:7] for i in range(1, text.count('fill="') + 1))
    assert fills <= set(P)
    assert vectorize.POT in fills
    assert r["paths"] < 20
