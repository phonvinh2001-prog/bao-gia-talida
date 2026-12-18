"""Tạo tai_nguyen.json: phông chữ nhúng vào PDF (Liberation Sans, giấy phép OFL, cùng kích thước chữ với Arial)
và ảnh tiêu đề công ty. Chỉ cần chạy lại khi đổi ảnh hoặc phông.
Cần: pip install fonttools pillow
"""
import base64, glob, io, json, os, zipfile, zlib
from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = r"C:\Windows\Fonts\LiberationSans-%s.ttf"
b64 = lambda b: base64.b64encode(b).decode()

chars = set(range(0x20, 0x7F)) | set(range(0xA0, 0x100)) | set(range(0x1EA0, 0x1EFA))
chars |= {ord(c) for c in "ĂăĐđĨĩŨũƠơƯư–—‘’“”•…₫≤≥"}

out = {"fonts": {}}
for key, name in dict(R="Regular", B="Bold", I="Italic").items():
    o = subset.Options(hinting=False, layout_features=[], name_IDs=[0, 1, 2, 4, 6, 13, 14], notdef_outline=True)
    f = TTFont(FONTS % name)
    s = subset.Subsetter(o)
    s.populate(unicodes=chars)
    s.subset(f)
    buf = io.BytesIO()
    f.save(buf)
    em, cmap, hmtx = f["head"].unitsPerEm, f.getBestCmap(), f["hmtx"]
    miss = [chr(c) for c in chars if c not in cmap]
    out["fonts"][key] = dict(
        name="LiberationSans-" + name, raw=len(buf.getvalue()), data=b64(zlib.compress(buf.getvalue(), 9)),
        box=[round(v * 1000 / em) for v in (f["head"].xMin, f["head"].yMin, f["head"].xMax, f["head"].yMax)],
        # ký tự -> [số glyph, bề rộng /1000]
        map={chr(c): [f.getGlyphID(g), round(hmtx[g][0] * 1000 / em)] for c, g in sorted(cmap.items())})
    print(name, len(buf.getvalue()), "byte; thiếu:", miss)

z = zipfile.ZipFile(glob.glob(os.path.join(os.path.dirname(HERE), "*TCHT.xlsx"))[0])
im = Image.open(io.BytesIO(z.read("xl/media/image3.png"))).convert("RGBA")
bg = Image.new("RGB", im.size, "white")
bg.paste(im, mask=im.split()[3])
bg.paste("white", (0, 0, 30, 8))  # vết gạch thừa ở góc ảnh gốc
buf = io.BytesIO()
bg.save(buf, "JPEG", quality=92, subsampling=0)
out["img"] = dict(w=im.width, h=im.height, data=b64(buf.getvalue()))
p = os.path.join(HERE, "tai_nguyen.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(os.path.getsize(p) // 1024, "KB")
