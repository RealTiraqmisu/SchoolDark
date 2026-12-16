"""สร้าง data dictionary 2 ฉบับจาก ER v3 + เล่มโครงงาน 1 (plan 366 ของเลขา · 2026-12-13)

อ่านอย่างเดียว:
  - materials/wiki/erd-by-claude.drawio  แท็บแรก "ER ทั้งระบบ (ต้นฉบับ · แก้ที่นี่ที่เดียว) v3"
  - materials/wiki/books/final-report.md    หัวข้อ 3.4.6 Data Dictionary (56 ตาราง · camelCase)
เขียน:
  - materials/raw/erd/data-dict-proj1-snake.md  ฉบับเล่ม แปลงชื่อเป็น snake_case ตาม v3
  - materials/wiki/erd/data-dict-v3.md           ฉบับจากผัง v3 + จุดชนข้ามทีม

รันจากราก repo:  python materials/tools/erd_v3_datadict.py
รันซ้ำได้ทุกครั้งที่แก้ผัง v3 (ไฟล์ md สองไฟล์ถูกเขียนทับทั้งไฟล์ ห้ามแก้มือ)
"""
import base64
import datetime
import html
import re
import sys
import urllib.parse
import zlib
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
DRAWIO = ROOT / "materials/wiki/erd-by-claude.drawio"
BOOK = ROOT / "materials/wiki/books/final-report.md"
OUT1 = ROOT / "materials/raw/erd/archive/data-dict-proj1-snake.md"  # plan 381: เลิกใช้แล้ว
OUT2 = ROOT / "materials/raw/erd/archive/data-dict-v3.md"  # plan 381: เลิกใช้แล้ว ไฟล์หลักคือ wiki/erd/data-dict/

TEAM_FILL = {"#2DD4BF": "A", "#FACC15": "C", "#F87171": "B"}
GROUP_FILL = {
    "#dae8fc": ("ฟ้า", "ของเนยสด"),
    "#ffe6cc": ("ส้ม · ตั้งค่าโรงเรียน", "ของแคร์"),
    "#f8cecc": ("ชมพู · ข้อมูลอ้างอิงที่อยู่", "ของแคร์"),
    "#fff2cc": ("เหลืองอ่อน · ข้อมูลบุคลากร", "ของแคร์"),
    "#d5e8d4": ("เขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ)", "ของแคร์"),
    "#e1d5e7": ("ม่วง · ลา/บัตร ต้องถามก่อน (ยังไม่มีไฟล์ final ของแคร์)", "ของแคร์"),
}


# ---------------------------------------------------------------- ชื่อ
def snake(name):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    return s.lower()


def singular(s):
    if s.endswith("ies"):
        return s[:-3] + "y"
    if s.endswith("s") and not s.endswith("ss"):
        return s[:-1]
    return s


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def norm_noid(s):
    n = norm(s)
    return n[:-2] if n.endswith("id") else n


# ---------------------------------------------------------------- อ่านผัง v3
def sval(style, key):
    m = re.search(key + r"=([^;]+)", style or "")
    return m.group(1) if m else None


def text(cell):
    v = html.unescape(cell.get("value") or "")
    v = re.sub(r"<br\s*/?>|</div>|</p>", "\n", v)
    v = re.sub(r"<[^>]+>", "", v)
    v = v.replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", v).strip()


def geo(cell):
    g = cell.find("mxGeometry")
    if g is None:
        return 0.0, 0.0
    return float(g.get("x") or 0), float(g.get("y") or 0)


def load_v3():
    root = ET.parse(DRAWIO).getroot()
    diag = root.findall("diagram")[0]
    model = diag.find("mxGraphModel")
    if model is None:
        raw = zlib.decompress(base64.b64decode(diag.text), -15).decode()
        model = ET.fromstring(urllib.parse.unquote(raw))
    cells = list(model.iter("mxCell"))
    byid = {c.get("id"): c for c in cells}
    kids = {}
    for c in cells:
        kids.setdefault(c.get("parent"), []).append(c)
    notes = {c.get("id"): text(c) for c in cells}

    tables = []
    for c in cells:
        st = c.get("style") or ""
        cid = c.get("id") or ""
        if "shape=table;" not in st or cid.startswith("v3-old-") or "-ex-" in cid:
            continue
        name = text(c)
        rows = [r for r in kids.get(cid, []) if "shape=tableRow" in (r.get("style") or "")]
        rows.sort(key=lambda r: geo(r)[1])
        cols = []
        for r in rows:
            rc = sorted(kids.get(r.get("id"), []), key=lambda x: geo(x)[0])
            vals = [text(x) for x in rc] + ["", "", ""]
            fills = {(sval(x.get("style"), "fillColor") or "").upper() for x in rc}
            fills.add((sval(r.get("style"), "fillColor") or "").upper())
            team = next((TEAM_FILL[f] for f in fills if f in TEAM_FILL), "")
            cols.append({"key": vals[0], "name": vals[1], "desc": vals[2], "team": team})
        # คำอธิบายตาราง + ป้าย merge: กล่องข้อความในกลุ่มเดียวกัน
        desc, merge = "", notes.get(cid + "-mergenote", "")
        if not desc:
            desc = notes.get(cid + "-desc", "")
        parent = c.get("parent")
        if parent and parent != "1":
            for s in kids.get(parent, []):
                if s is c or "shape=table" in (s.get("style") or ""):
                    continue
                t = text(s)
                if not t:
                    continue
                if ("✓ merge" in t or "⚠️ ชน" in t) and not merge:
                    merge = t
                elif not desc and not ("✓ merge" in t or "⚠️ ชน" in t):
                    desc = t
        tables.append({
            "id": cid, "name": name, "cols": cols, "desc": desc,
            "merge": re.sub(r"\s+", " ", merge).strip(),
            "head_fill": (sval(c.get("style"), "fillColor") or "").lower(),
            "head_font": (sval(c.get("style"), "fontColor") or "").upper(),
        })
    h3 = notes.get("v3-tb-pg-master-h3", "")
    meet = [notes.get(k, "") for k in ("v3-meetnote-hint", "v3-meetnote-l1", "v3-meetnote-l2",
                                       "v3-meetnote-r1", "v3-meetnote-r2")]
    old = [text(c) for c in cells if (c.get("id") or "").startswith("v3-old-")
           and "shape=table;" in (c.get("style") or "")]
    return tables, h3, meet, old


def is_merged(t):
    """merge แล้ว: ป้ายในผังเขียน "ใช้ตารางทีม B" (plan 378 เลิกใช้หัวดำชื่อแดง) · รองรับผังเก่าที่หัวดำชื่อแดง"""
    return "ใช้ตารางทีม" in t["merge"] or (t["head_fill"] == "#1a1a1a" and t["head_font"] == "#F87171")


def status(t):
    if is_merged(t):
        return "merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)"
    if t["head_fill"] == "#1a1a1a":
        f = t["head_font"]
        if f == "#2DD4BF":
            return "ตารางของทีม A ที่เอามาใช้"
        if f == "#FACC15":
            return "ตารางของทีม C"
        if f == "#FFFFFF":
            return "⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว)"
    g = GROUP_FILL.get(t["head_fill"])
    return f"ยังไม่เกี่ยวกับ merge · กลุ่ม{g[0]} {g[1]}" if g else "ยังไม่เกี่ยวกับ merge"


# ---------------------------------------------------------------- อ่านเล่ม
def load_book():
    lines = BOOK.read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("### 3.4.6 Data Dictionary"))
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("## "))
    sec = lines[start:end]
    intro, tables, cur = [], [], None
    # หัวตารางในเล่มเขียนหลายแบบ: **ตาราง X** · **ตาราง** **X** · **ตารา**ง **X** · ตาราง **X**
    title_re = re.compile(r"^(?:\*\*)?ตารา\**ง\**\s*\**\s*([A-Za-z]+)(.*?)\**\s*$")
    for l in sec[1:]:
        m = title_re.match(l)
        if m:
            cur = {"name": m.group(1), "suffix": m.group(2).replace("*", "").strip(), "cols": []}
            tables.append(cur)
            continue
        if cur is None:
            intro.append(l)
            continue
        if l.startswith("|") and not l.startswith("| ---") and not l.startswith("| Column"):
            parts = [p.strip() for p in l.strip().strip("|").split("|")]
            parts += [""] * (4 - len(parts))
            cur["cols"].append({"name": parts[0], "key": parts[1], "type": parts[2], "desc": parts[3]})
    while intro and not intro[-1].strip():
        intro.pop()
    return intro, tables


# ---------------------------------------------------------------- จับคู่
def match_table(book_name, v3_by_name):
    s = snake(book_name)
    for cand in (s, singular(s), "app_" + s, "admission_" + s):
        if cand in v3_by_name:
            return cand
    return None


def match_cols(bcols, vcols):
    """คืน dict index เล่ม -> index v3 แบบหนึ่งต่อหนึ่ง"""
    used, out = set(), {}

    def clean(d):
        return re.sub(r"[🟡⚠️\s]", "", d)

    rules = [
        lambda b, v: norm(snake(b["name"])) == norm(v["name"]),
        lambda b, v: norm_noid(b["name"]) == norm_noid(v["name"]),
        lambda b, v: b["key"] == v["key"] and b["key"] in ("PK", "FK", "UK")
        and any(f(norm_noid(x), norm_noid(y)) for f in (str.endswith, str.startswith)
                for x, y in ((v["name"], b["name"]), (b["name"], v["name"]))),
        lambda b, v: clean(b["desc"]) and clean(b["desc"]) == clean(v["desc"]),
        lambda b, v: b["key"] == "PK" == v["key"],
    ]
    for rule in rules:
        for i, b in enumerate(bcols):
            if i in out:
                continue
            hits = [j for j, v in enumerate(vcols) if j not in used and rule(b, v)]
            if len(hits) == 1:
                out[i] = hits[0]
                used.add(hits[0])
    return out


def composite(name, colmap):
    # "(docType, signatoryID)" -> "(doc_type, signatory_id)"
    inner = [x.strip() for x in name.strip("()").split(",")]
    return "(" + ", ".join(colmap.get(x, snake(x)) for x in inner) + ")"


# ---------------------------------------------------------------- เขียนไฟล์
def md_cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def main():
    v3, h3, meet, old = load_v3()
    v3_by_name = {t["name"]: t for t in v3}
    intro, book = load_book()
    today = datetime.date.today().isoformat()

    # จับคู่ตาราง + คอลัมน์
    pairs = []  # (book_table, v3_name or None, colmatch)
    for bt in book:
        vn = match_table(bt["name"], v3_by_name)
        cm = match_cols(bt["cols"], v3_by_name[vn]["cols"]) if vn else {}
        pairs.append((bt, vn, cm))
    book_of_v3 = {vn: (bt, cm) for bt, vn, cm in pairs if vn}

    # ---------------- ไฟล์ 1
    o = []
    o.append("# Data Dictionary ฉบับเล่มโครงงาน 1 · ชื่อแบบ snake_case ตาม ER v3")
    o.append("")
    o.append(f"> สร้างด้วยสคริปต์ `materials/tools/erd_v3_datadict.py` เมื่อ {today} · **ห้ามแก้มือ** (รันสคริปต์ใหม่แทน)")
    o.append("> ที่มา: `wiki/books/final-report.md` หัวข้อ 3.4.6 (เหมือน `archive/data-dict-by-opencode-doc-layout.docx` 8 พ.ย.)")
    o.append("> เปลี่ยนเฉพาะ **ชื่อตารางและชื่อคอลัมน์** ให้ตรงกับแท็บ v3 ใน `erd/erd-by-claude.drawio` · Key, Type และ Description คงตามเล่มทุกตัวอักษร")
    o.append("> ชื่อที่ไม่มีใน v3 แปลง camelCase เป็น snake_case ตรง ๆ แล้วติด † ไว้ · ฉบับที่ตรงกับผังล่าสุดคือ `data-dict-v3.md`")
    o.append("")
    o.append("## ชื่อตาราง: เดิม → ใหม่")
    o.append("")
    o.append("| # | ชื่อเดิม (เล่ม) | ชื่อใหม่ (v3) |")
    o.append("|---|---|---|")
    for n, (bt, vn, cm) in enumerate(pairs, 1):
        o.append(f"| ก.{n} | {bt['name']} | {vn or snake(bt['name']) + ' †'} |")
    o.append("")
    o.append("## พจนานุกรมข้อมูล")
    o.append("")
    o.extend(intro)
    o.append("")
    miss_cols_total = 0
    for n, (bt, vn, cm) in enumerate(pairs, 1):
        tname = vn or snake(bt["name"]) + " †"
        suffix = f" {bt['suffix']}" if bt["suffix"] else ""
        o.append(f"### ตารางที่ ก.{n} {tname}{suffix}")
        o.append("")
        o.append("| Column Name | Key | Type | Description |")
        o.append("| --- | --- | --- | --- |")
        vcols = v3_by_name[vn]["cols"] if vn else []
        colmap = {}
        for i, b in enumerate(bt["cols"]):
            if i in cm:
                colmap[b["name"]] = vcols[cm[i]]["name"]
        for i, b in enumerate(bt["cols"]):
            if b["name"].startswith("("):
                nm = composite(b["name"], colmap)
            elif i in cm:
                nm = vcols[cm[i]]["name"]
            else:
                nm = snake(b["name"]) + " †"
                miss_cols_total += 1
            o.append(f"| {md_cell(nm)} | {b['key']} | {b['type']} | {md_cell(b['desc'])} |")
        o.append("")
    o.append("---")
    o.append("")
    o.append(f"† = ไม่มีชื่อนี้ในแท็บ v3 (แปลงชื่อตรง ๆ) · ทั้งเล่มมี {miss_cols_total} คอลัมน์")
    o.append("")
    OUT1.write_text("\n".join(o), encoding="utf-8", newline="\n")

    # ---------------- ไฟล์ 2
    # กลุ่มตามเล่ม ("ตารางที่ ก.X ถึง ก.Y เป็นกลุ่ม...") · โน้ต h3 บนผังเป็นของ plan 211 ยังไม่ครบตารางใหม่
    groups = []
    for l in intro:
        m = re.search(r"ก\.(\d+) ถึง ก\.(\d+) เป็น(?:กลุ่ม)?(.+?)\*?\s*$", l)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            names = [vn for bt, vn, _ in pairs[a - 1:b] if vn]
            groups.append((m.group(3).strip(), names))
    placed = {n for _, ns in groups for n in ns}
    if "exam_room" in v3_by_name and "exam_room" not in placed and groups:
        groups[0][1].append("exam_room")  # ห้องสอบ อยู่กลุ่มรับสมัคร (โน้ต h3)
        placed.add("exam_room")
    rest = [t["name"] for t in v3 if t["name"] not in placed]
    if rest:
        groups.append(("ตารางที่เล่มโครงงาน 1 ยังไม่มี (ลา/บัตร ม่วง = ต้องถามก่อน)", rest))

    conflicts = [t for t in v3 if t["merge"] or (t["head_fill"] == "#1a1a1a")]
    team_rows = [(t["name"], c) for t in v3 for c in t["cols"] if c["team"] in ("A", "C")]
    camel_left = [(t["name"], c["name"]) for t in v3 for c in t["cols"]
                  if re.search(r"[a-z][A-Z]", c["name"])]
    only_v3 = [t["name"] for t in v3 if t["name"] not in book_of_v3]
    only_book = [bt["name"] for bt, vn, _ in pairs if not vn]

    o = []
    o.append("# Data Dictionary ฉบับ ER v3 (ผังล่าสุด) · พร้อมจุดชนข้ามทีม A / C")
    o.append("")
    o.append(f"> สร้างด้วยสคริปต์ `materials/tools/erd_v3_datadict.py` เมื่อ {today} · **ห้ามแก้มือ** แก้ที่ผังแล้วรันสคริปต์ใหม่")
    o.append("> ที่มา: แท็บ \"ER ทั้งระบบ (ต้นฉบับ · แก้ที่นี่ที่เดียว) v3\" ใน `materials/wiki/erd-by-claude.drawio`")
    o.append("> ผังไม่มีชนิดข้อมูล · ช่อง Type ยืมจากเล่มโครงงาน 1 เมื่อจับคู่คอลัมน์ได้ · \"—\" = คอลัมน์ใหม่ที่เล่มยังไม่มี")
    o.append("> ช่อง \"ทีมขอ\" อ่านจากสีพื้นแถว (ฟ้าเขียว `#2DD4BF` = A · เหลือง `#FACC15` = C) · สถานะตารางอ่านจากสีหัวตาราง ตามคำอธิบายสีในผัง")
    o.append("")
    o.append(f"**ทั้งหมด {len(v3)} ตาราง · {sum(len(t['cols']) for t in v3)} คอลัมน์** · merge แล้ว "
             f"{sum(1 for t in v3 if is_merged(t))} ตาราง · "
             f"ชนแต่ยังไม่ตกลง {sum(1 for t in v3 if t['head_fill']=='#1a1a1a' and t['head_font']=='#FFFFFF')} ตาราง")
    o.append("")
    o.append("## 1. จุดชนข้ามทีม")
    o.append("")
    o.append("### 1.1 รายตาราง (จากป้ายดำเหนือตารางในผัง)")
    o.append("")
    o.append("| ตาราง | สถานะ | ชนกับทีม | ป้ายในผัง |")
    o.append("|---|---|---|---|")
    def clash(t):
        return sorted(set(re.findall(r"ชน\s+([AC])\b", t["merge"])))
    # ยังไม่ตกลง → merge แล้วแต่ยังชน → merge แล้วเรียบร้อย
    conflicts.sort(key=lambda t: (0 if t["head_font"] == "#FFFFFF" else 1 if clash(t) else 2))
    for t in conflicts:
        teams = clash(t)
        merged = sorted(set(re.findall(r"merge\s+([AC])\b", t["merge"])))
        who = ", ".join(teams) if teams else "—"
        if merged:
            who += f" (merge จาก {', '.join(merged)})"
        st = status(t)
        if teams and t["head_font"] != "#FFFFFF":
            st += " · ⚠️ แต่ยังมีจุดชน"
        o.append(f"| {t['name']} | {st} | {who} | {md_cell(t['merge']) or '—'} |")
    o.append("")
    o.append("### 1.2 คอลัมน์ที่เพิ่มหรือเปลี่ยนเพราะทีมอื่นขอ (แถวพื้นสีทีม)")
    o.append("")
    o.append("| ตาราง | คอลัมน์ | Key | ทีมที่ขอ | Description |")
    o.append("|---|---|---|---|---|")
    for tn, c in team_rows:
        o.append(f"| {tn} | {c['name']} | {c['key']} | {c['team']} | {md_cell(c['desc'])} |")
    o.append("")
    o.append("### 1.3 โน้ตสำหรับคุยรวม DB (คัดจากกล่องโน้ตในผังตรงตัว)")
    o.append("")
    for blk in meet:
        if blk:
            for l in blk.splitlines():
                o.append("> " + l)
            o.append(">")
    o.append("")
    o.append("## 2. ต่างจากเล่มโครงงาน 1 ตรงไหน")
    o.append("")
    o.append(f"- ตารางที่มีใน v3 แต่เล่มไม่มี ({len(only_v3)}): " + (", ".join(f"`{x}`" for x in only_v3) or "—"))
    o.append(f"- ตารางที่มีในเล่มแต่ v3 ไม่มี ({len(only_book)}): " + (", ".join(f"`{x}`" for x in only_book) or "—"))
    renamed = [(bt["name"], vn) for bt, vn, _ in pairs if vn and snake(bt["name"]) != vn]
    o.append(f"- เปลี่ยนชื่อมากกว่าแปลง snake_case ({len(renamed)}): " + ", ".join(f"`{a}` → `{b}`" for a, b in renamed))
    o.append("")
    o.append("| ตาราง | คอลัมน์ใหม่ใน v3 | คอลัมน์ในเล่มที่ v3 ไม่มี |")
    o.append("|---|---|---|")
    for t in v3:
        if t["name"] not in book_of_v3:
            continue
        bt, cm = book_of_v3[t["name"]]
        new = [c["name"] for j, c in enumerate(t["cols"]) if j not in cm.values()]
        gone = [b["name"] for i, b in enumerate(bt["cols"]) if i not in cm]
        if new or gone:
            o.append(f"| {t['name']} | {', '.join(new) or '—'} | {', '.join(gone) or '—'} |")
    o.append("")
    o.append(f"- ชื่อคอลัมน์ที่ยังเป็น camelCase ในผัง v3 ({len(camel_left)}): "
             + (", ".join(f"`{a}.{b}`" for a, b in camel_left) or "—"))
    o.append(f"- กล่อง \"(เดิม)\" ที่เก็บไว้ดูเทียบ ไม่นับเป็นตาราง: " + ", ".join(old))
    o.append("")
    o.append("## 3. พจนานุกรมข้อมูล")
    o.append("")
    n = 0
    for gname, names in groups:
        o.append(f"### {gname} ({len(names)})")
        o.append("")
        for tn in names:
            t = v3_by_name[tn]
            n += 1
            bt, cm = book_of_v3.get(tn, (None, {}))
            back = {j: i for i, j in cm.items()}
            o.append(f"#### {n}. {tn}")
            o.append("")
            o.append(f"- สถานะ: {status(t)}")
            if t["merge"]:
                o.append(f"- ป้ายในผัง: {t['merge']}")
            if t["desc"]:
                o.append(f"- คำอธิบาย: {t['desc']}")
            o.append(f"- ในเล่มโครงงาน 1: {('`' + bt['name'] + '`') if bt else 'ไม่มี (ตารางใหม่)'}")
            o.append("")
            o.append("| Column | Key | Type | Description | ทีมขอ |")
            o.append("| --- | --- | --- | --- | --- |")
            for j, c in enumerate(t["cols"]):
                typ = bt["cols"][back[j]]["type"] if j in back else "—"
                desc = c["desc"] or (bt["cols"][back[j]]["desc"] if j in back else "") or "ยังไม่มีคำอธิบาย"
                o.append(f"| {md_cell(c['name'])} | {c['key']} | {typ} | {md_cell(desc)} | {c['team']} |")
            o.append("")
    OUT2.write_text("\n".join(o), encoding="utf-8", newline="\n")

    # รายงานสั้นสำหรับตรวจ
    print("v3 tables:", len(v3), "| book tables:", len(book))
    print("book->v3 unmatched tables:", only_book)
    print("v3 only:", only_v3)
    print("book cols not in v3:", miss_cols_total)
    for bt, vn, cm in pairs:
        gone = [b["name"] for i, b in enumerate(bt["cols"]) if i not in cm]
        if gone:
            print("   ", bt["name"], "->", vn, ":", gone)
    print("grouped:", sum(len(ns) for _, ns in groups), "rest:", rest)
    print("camel left:", camel_left)
    print("wrote", OUT1.relative_to(ROOT), "and", OUT2.relative_to(ROOT))


if __name__ == "__main__":
    sys.exit(main())
