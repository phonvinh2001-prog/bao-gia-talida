"""Ghép app.html + bảng giá + phông chữ, ảnh tiêu đề (tai_nguyen.json) thành 1 file: 'Bao gia TALIDA.html'.
Chạy:  python nguon/build.py
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def meta(pid, base, name, conf, thick):
    """Thông tin suy ra từ mã: cách tính m2, xương đi kèm, mô tả in trên báo giá."""
    t = thick
    m = dict(short=re.sub(r"^TAL-", "", base), sys="Hệ trần nhôm", nm="", sc=False, f=None, ok=True,
             panel=None, fr=[], moc=[], noi=[], ron=[],
             sf="sơn PE ngoài trời tiêu chuẩn, không đục lỗ", qc="", pk="không bao gồm")
    b = m["short"]
    if b.startswith("LS"):
        m.update(nm="LAY-IN T-SHAPED", sf="không đục lỗ hoặc đục lỗ tiêu chuẩn", qc=f"600x600x{t} mm",
                 panel=.36, fr=["T3660", "T1220", "T610"],
                 pk="khung xương T-Shaped theo định mức" if pid.endswith("-K") else "chưa bao gồm (chỉ tấm trần)")
    elif b.startswith("LB"):
        m.update(nm="LAY-IN T-BLACK", sf="không đục lỗ hoặc đục lỗ tiêu chuẩn", qc=f"600x600x{t} mm", panel=.36,
                 fr=["XTB3000", "XTB600"], moc=["MTB"], noi=["NTB"],
                 pk="T chính 1.62 m/m2, T phụ 1.62 m/m2, móc 2 chiếc/m2, nối 0.5 chiếc/m2")
    elif b.startswith("CP"):
        s = re.match(r"CP(\d+)x(\d+)$", b)
        w, h = (int(s[1]), int(s[2])) if s else (600, 600)
        m.update(nm="CLIP-IN", sf="không đục lỗ hoặc đục lỗ tiêu chuẩn", qc=f"{w}x{h}x{t} mm", panel=w * h / 1e6,
                 fr=["XTG"], moc=["MXTG"], noi=["NXTG"],
                 pk="khung xương và phụ kiện tiêu chuẩn" if s else
                 "khung tam giác 1.8 m/m2, móc treo 2 chiếc/m2, nối 0.4 chiếc/m2")
    elif b.startswith("CELTG"):
        s = b[5:]
        m.update(nm="CELL TAM GIÁC", sc=True, sf="không đục lỗ", qc=f"{s}x{s}x{s}x{t} mm", moc=["MCELL"],
                 pk="móc treo 1.5 chiếc/m2")
    elif b.startswith("CEL"):
        s = b[3:]
        m.update(short="CELL" + s, nm="CELL (CARO)", sc=True, sf="không đục lỗ", qc=f"{s}x{s}x50x15x{t} mm",
                 moc=["MCELL"], pk="móc treo 1.5 chiếc/m2")
    elif b.startswith("U"):
        w = b[1:3]
        fr = {"30": ["TAL-XU30"], "40": ["TAL-XU40"], "50": ["TAL-XU50-B", "TAL-XU50-A"], "60": ["TAL-XU60"]}[w]
        # PDF ghi rõ: khoảng cách tim đến tim 100 mm
        m.update(nm=f"U{w}-SHAPED", sc=True, f=.1, fr=fr, qc=f"{b[1:]}x{t} mm, tim đến tim 100 mm")
    elif re.match(r"(C-?|G|S|B-?)\d", b):
        k, n = b[0], int(re.search(r"\d+", b)[0])
        short = f"{k}{n}"
        f, ok = n / 1000, True
        if k == "B":  # bảng kê mẫu: B180 tính 0.2 m2/m dài (gồm khe 20 mm); các mã B khác suy ra
            f, ok = {180: (.2, True), 130: (.15, False), 80: (.1, False), 30: (.05, False)}[n]
        elif short == "C85":
            f, ok = .1, False
        elif short == "C110":
            ok = False
        fr = {"C": "TAL-XC", "G": "TAL-G", "S": "TAL-S", "B": "TAL-MB"}[k]
        fr = {"C85": "TAL-XC85", "C110": "TAL-XC110"}.get(short, fr)
        m.update(short=short, nm=f"{short}-SHAPED", sc=True, f=f, ok=ok, fr=[fr], qc=f"{n}x{t} mm",
                 ron={"C85": ["RON-C85"]}.get(short, ["TMB"] if k == "B" else []))
    elif re.match(r"M-\d", b):
        n = int(b[2:])
        m.update(short=f"M{n}", sys="Hệ tấm ốp nhôm", nm=f"M{n}", sc=True, f=n / 1000, ok=False, qc=f"{n}x{t} mm")
    elif re.match(r"P-\d", b):
        n = int(b[2:])
        m.update(short=f"P{n}", nm=f"P{n}", sc=True, f=n / 1000, ok=False, qc=f"{n}x{t} mm")
    elif re.match(r"V[JW]?100", b):
        m.update(nm=f"{b}-SCREEN", sc=True, f=.1, ok=False, fr=["XVS"], qc=f"100x{t} mm")
    elif b == "D50":
        m.update(nm="ROUND TUBE D50", f=.1, ok=False, sf="nhôm thô, sơn phủ tính riêng", qc=f"ống tròn D50, dày {t} mm",
                 pk="khung thép 1.0 m/m2")
    elif b.startswith("H-"):
        s = b[2:]
        w, h = map(int, s.split("x"))
        m.update(nm="HOOK-ON", panel=w * h / 1e6, sf="sơn tĩnh điện màu trắng tiêu chuẩn", qc=f"{s}x{t} mm",
                 pk="khung thép 1.0 m/m2, kẹp treo 2 chiếc/m2")
    elif b.startswith(("TG-", "LG-")):
        d3 = " 3D" if b.endswith("3D") else ""
        nm, qc = {"TG-800": ("TAM GIÁC VUÔNG", "800x800x1130"), "TG-1000": ("TAM GIÁC ĐỀU", "1000x1000x1000"),
                  "LG-700": ("LỤC GIÁC", "404x700")}[b.replace("-3D", "")]
        m.update(nm=nm + d3, sf="sơn tĩnh điện màu trắng tiêu chuẩn", qc=f"{qc}, dày {t} mm", pk="khung thép đồng bộ")
    elif b.startswith("SL-"):
        n = b[3:]
        f = {"85C": .1, "85R": .1, "132Z": .132}[n]
        m.update(short=n, sys="Lam nhôm chắn nắng", nm=n, sc=True, f=f, ok=False, qc=f"{re.sub('[A-Z]', '', n)}x{t} mm",
                 fr={"85C": ["TAL-L85C"], "85R": ["TAL-L85R"]}.get(n, []),
                 moc={"132Z": ["TAL-MT132"], "85C": ["MK85C"]}.get(n, []))
    else:
        raise SystemExit("Chưa có quy tắc cho mã " + pid)
    return m


def products():
    out = []
    for ln in open(os.path.join(HERE, "bang_gia.tsv"), encoding="utf-8").read().splitlines()[1:]:
        pid, base, name, conf, thick, unit, price = ln.split("\t")
        p = dict(id=pid, base=base, name=name, conf=conf, t=thick, unit=unit, price=int(price) if price else None)
        if unit == "m2":
            p.update(meta(pid, base, name, conf, thick), main=True)
        else:
            L = re.search(r"[Dd]ài (\d+)|x(3000)", conf)
            p.update(main=False, short=pid, len=int(L[1] or L[2]) / 1000 if L else None)
        out.append(p)
    ids = {p["id"] for p in out}
    for p in out:
        for k in ("fr", "moc", "noi", "ron"):
            assert set(p.get(k, [])) <= ids, (p["id"], k)
    return out


if __name__ == "__main__":
    P = products()
    html = open(os.path.join(HERE, "app.html"), encoding="utf-8").read()
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace("/*PRODUCTS*/[]", js(P)).replace("/*RES*/{}", js(json.load(open(os.path.join(HERE, "tai_nguyen.json"), encoding="utf-8"))))
    out = os.path.join(ROOT, "Bao gia TALIDA.html")
    open(out, "w", encoding="utf-8").write(html)
    print(len(P), "mã;", round(len(html) / 1024), "KB ->", out)
