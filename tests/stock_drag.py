"""Stock Mochy: render the ZIP on a synthetic moving sheet with no morph uniform."""

import hashlib
import json
import zipfile

import numpy as np
from runtime import archive, draw, effect, glass, rgba, settings, sk, surface, tex

z = zipfile.ZipFile(archive)
m = json.loads(z.read("manifest.json"))
screen = m["theme"]["screen"]
assert screen["when"] == "sheetBend"
assert m["player"]["open"] == "morph" and settings["coverStyle"] == "card"
assert all(
    v.get("background", m["player"]["background"])[-1]["shader"] == "shaders/shoulder.agsl"
    for v in m["player"]["variants"]
)


def compile_shader(path):
    return sk.RuntimeEffect.MakeForShader(z.read(path).decode())


rim = compile_shader("shaders/shoulder.agsl")
lens = compile_shader(screen["shader"])
args = {key: settings[value[1:]] for key, value in screen["uniforms"].items()}
assert {u.name for u in lens.uniforms()} == set(args) | {"size", "density"}
assert "morph" not in args and "time" not in args and args["sheetBend"] == 1


def grad(w, h, dp, phase):
    g = sk.GradientShader.MakeLinear(
        [sk.Point(0, 0), sk.Point(41 * dp, 25 * dp)],
        (
            [0xFF051A49, 0xFF1786EF, 0xFF3ADFDA, 0xFFEA90B2, 0xFF962C61]
            if phase == 0
            else [0xFF811944, 0xFFFF9530, 0xFFF7E833, 0xFF937A00, 0xFF350817]
        ),
        None,
        sk.TileMode.kMirror,
    )
    return draw(surface(w, h), g)


def fast_out(p):
    # FastOutSlowInEasing on the first 18% of the travel.
    if p >= 0.18:
        return 1.0
    if p <= 0:
        return 0.0
    l, r = 0.0, 1.0
    for _ in range(18):
        t = (l + r) * 0.5
        if 1.2 * t - 1.8 * t * t + 1.6 * t * t * t < p / 0.18:
            l = t
        else:
            r = t
    return t * t * (3 - 2 * t)


def run(dp, width, height):
    w, h = round(width * dp), round(height * dp)
    pages = [grad(w, h, dp, i) for i in (0, 1)]
    field = grad(w, h, dp, 1)
    sheen = draw(surface(w, h), effect(rim, size=[w, h], density=dp, cover=rgba(0xFF2471FA)))
    mat = surface(w, h)
    paint = mat.getCanvas()
    paint.clear(0xFF152349)
    paint.drawImage(field, 0, 0, sk.SamplingOptions(), sk.Paint(Alphaf=0.28))
    paint.drawImage(sheen, 0, 0)
    sheet = mat.makeImageSnapshot()

    def filter_image(img, **changes):
        shader = effect(lens, tex(img), size=[w, h], density=dp, **{**args, **changes})
        return draw(surface(w, h), shader)

    def compose(p, page=0, dim=0, frac=0):
        # Stock uses a rounded, translated clip. Its native glass disappears
        # under the incoming backdrop; the theme can only read the result.
        x = round(32 * dp * (1 - p))
        y = round((h - 144 * dp) * (1 - p)) + frac
        height = (48 + (h / dp - 48) * p) * dp
        radius = 20 * dp * (1 - p)
        f = surface(w, h)
        c = f.getCanvas()
        c.clear(0xFF000000)
        c.drawImage(
            pages[page],
            0,
            0,
            sk.SamplingOptions(),
            sk.Paint(Alphaf=min(1, max(0, (0.97 - p) / 0.22))),
        )
        c.save()
        c.clipRRect(
            sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x, y, w - 2 * x, height), radius, radius), True
        )
        if p < 0.18:
            margin = round(m["glass"]["margin"] * dp)
            bh = round(height)
            native = glass(
                tex(pages[page], margin - x, margin - y),
                w - 2 * x,
                bh,
                margin,
                dp,
                kind=1,
                rd=radius,
                morph=0,
            )
            c.save()
            c.translate(x - margin, y - margin)
            c.drawPaint(sk.Paint(Shader=native))
            c.restore()
        alpha = fast_out(p)
        c.drawPaint(sk.Paint(Color=0xFF000000, Alphaf=alpha))
        c.drawImage(sheet, 0, y, sk.SamplingOptions(sk.FilterMode.kLinear), sk.Paint(Alphaf=alpha))
        if dim:
            c.drawPaint(sk.Paint(Color=0xFF000000, Alphaf=dim * alpha))
        c.restore()
        return f.makeImageSnapshot(), int(y)

    def diff(a, b):
        return np.abs(a.astype("int16") - b.astype("int16"))

    for page in pages:
        assert np.array_equal(page.toarray(), filter_image(page).toarray())
    # A page with the same two colours but no bevel gradient must stay intact.
    bars = surface(w, h)
    b = bars.getCanvas()
    b.clear(0xFFC2E3FF)
    b.drawRect(sk.Rect.MakeXYWH(w // 2, 0, w, h), sk.Paint(Color=0xFFFFE0C7))
    mimic = bars.makeImageSnapshot()
    assert np.array_equal(mimic.toarray(), filter_image(mimic).toarray())
    stops = (
        0,
        0.045,
        0.085,
        0.12,
        0.155,
        0.179,
        0.18,
        0.19,
        0.21,
        0.24,
        0.35,
        0.50,
        0.68,
        0.80,
        0.93,
        0.97,
        0.99,
        1,
    )
    checks = {}
    for p in stops:
        image, y = compose(p)
        frame = filter_image(image)
        result = frame.toarray()
        orig = image.toarray()
        delta = diff(orig, result)
        assert not delta[:y].any() and not delta[y + round(26 * dp) :].any(), (p, dp)
        assert not delta[..., 3].any()
        assert not delta[:, : int(32 * dp * (1 - p))].any()
        key = slice(y + round(2 * dp), y + round(19 * dp))
        value = delta[key, w // 4 : 3 * w // 4, :3].mean()
        if p == 0:
            assert value == 0
        if p >= 0.12:
            assert value > 3, (p, dp, value)
        if p in (0.18, 0.5, 0.8, 0.93):
            other, _ = compose(p, page=1)
            assert np.array_equal(
                orig[key, w // 4 : 3 * w // 4], other.toarray()[key, w // 4 : 3 * w // 4]
            )
            change = diff(result[key], filter_image(other).toarray()[key])
            assert change[:, w // 4 : 3 * w // 4, :3].mean() > 1, (p, dp)
        checks[p] = hashlib.sha256(result).digest()

    for p in (*reversed(stops), 0.18, 0.5, 0.5, 0.18, 1, 0):
        image, _ = compose(p)
        assert checks[p] == hashlib.sha256(filter_image(image).toarray()).digest()
    for dim in (0, 0.13, 0.34):
        for frac in (0, 0.33, 0.67):
            image, y = compose(0.50, dim=dim, frac=frac)
            orig = image.toarray()
            assert np.array_equal(orig, filter_image(image, sheetBend=0).toarray())
            assert np.array_equal(orig, filter_image(image, liquidness=0).toarray())
            delta = diff(orig, filter_image(image).toarray())
            assert not delta[:y].any() and not delta[y + round(27 * dp) :].any()
            mid = delta[y + round(2 * dp) : y + round(19 * dp), w // 4 : 3 * w // 4, :3]
            assert mid.mean() > 4, (dp, dim, frac, mid.mean())
            assert np.all(mid.mean(axis=(1, 2)) > 1), (dp, dim, frac)
    # The frame as a whole must not change if a solid surface hides the player.
    masked = surface(w, h)
    masked.getCanvas().clear(0xFF111111)
    overlay = masked.makeImageSnapshot()
    assert np.array_equal(overlay.toarray(), filter_image(overlay).toarray())
    print(
        "Stock compositing",
        dp,
        w,
        h,
        "OK: 18 stops both ways, hold, jumps, alternate page, off, tint, fractional offsets",
    )


if __name__ == "__main__":
    for config in ((1, 361, 780), (2, 390, 844), (2.75, 393, 852), (3.5, 412, 915)):
        run(*config)
