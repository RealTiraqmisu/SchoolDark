"""เทียบ data dict ทีม C ฉบับเดิม (จากเล่ม proj1) กับฉบับใหม่ที่ทีม C ส่งมา (plan 386 ฝั่งเลขา · 2026-12-16)

อ่าน:
  - materials/wiki/erd/data-dict/data-dict-team-c.md        (ฉบับเดิม · สร้างจากเล่ม)
  - materials/raw/erd/from-team-c/data-dic-teamC.md         (ฉบับใหม่ · อ่านอย่างเดียว)
เขียน:
  - materials/wiki/erd/team-c-old-vs-new-2026-12-16.md      (ทุกกลุ่ม)
  - materials/wiki/erd/team-c-old-vs-new-2026-12-16.drawio  (1 แท็บต่อกลุ่มใน DRAW_GROUPS)
รัน: python materials/tools/erd-overview/compare_team_c_versions.py
"""
import re
from pathlib import Path
from xml.sax.saxutils import escape

M = Path(__file__).resolve().parents[2]  # materials/
OLD = M / "wiki/erd/data-dict/data-dict-team-c.md"
NEW = M / "raw/erd/from-team-c/data-dic-teamC.md"
OUT_MD = M / "wiki/erd/team-c-old-vs-new-2026-12-16.md"
OUT_DIO = M / "wiki/erd/team-c-old-vs-new-2026-12-16.drawio"
DRAW_GROUPS = [1, 2, 3, 4, 5, 6, 7, 8]  # 1 แท็บต่อกลุ่ม

RENAME = {
    "DesirableCharacteristic": "trait",
    "CharacteristicRound": "trait_round",
    "CharacteristicEvaluation": "trait_evaluation",
    "CharacteristicEvalItem": "trait_evaluation_item",
}
COL_RENAME_GLOBAL = {"term_id": "semester_id"}


def snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def base_type(t):
    t = t.strip().upper().replace("NOT NULL", "").replace("NULL", "").strip()
    t = re.sub(r"\(.*?\)", "", t).strip()
    t = t.split(" DEFAULT")[0].strip().replace("\\", "")
    if t.startswith("ENUM"):
        return "VARCHAR[]" if t.startswith("ENUM[]") else "VARCHAR"  # ENUM → VARCHAR(n) + CHECK เปลี่ยนทั้งระบบ
    if t in ("UUID", "INTEGER", "INT", "SERIAL"):
        return "ID"  # UUID → INTEGER เปลี่ยนทั้งระบบ ไม่นับรายตาราง
    return t


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_old(text):
    tables, groups, group = {}, {}, None
    gno = 0
    cur = None
    for line in text.splitlines():
        if line.startswith("### "):
            gno += 1
            group = (gno, line[4:].strip())
        m = re.match(r"^#### \d+\. (\w+)", line)
        if m:
            cur = m.group(1)
            tables[cur] = []
            groups[cur] = group
            continue
        if cur and line.startswith("| ") and not line.startswith("| Column") and not line.startswith("| ---"):
            c = cells(line)
            if len(c) >= 4 and c[0]:
                ref = re.search(r"FK → (\w+)", c[2])
                tables[cur].append({"col": c[0], "type": c[1], "fk": ref.group(1) if ref else None, "desc": c[3]})
        if line.startswith("## ") and cur:
            cur = None
    return tables, groups


def parse_new(text):
    tables, groups = {}, {}
    group = None
    cur = None
    started = False
    for line in text.splitlines():
        m = re.match(r"^### กลุ่ม (\d+) (.+?) \(\d+ ตาราง\)", line)
        if m:
            group = (int(m.group(1)), m.group(2).strip())
        m = re.match(r"^#### [\d.]+ `(\w+)`", line)
        if m:
            cur = m.group(1)
            tables[cur] = []
            groups[cur] = group
            started = False
            continue
        if line.startswith("## "):
            cur = None
        if cur and started and not line.startswith("|"):
            cur = None
            continue
        if cur and line.startswith("|"):
            started = True
        if cur and line.startswith("| ") and not line.startswith("| Column") and not line.startswith("|---"):
            c = cells(line)
            if len(c) >= 5 and c[0]:
                ref = re.search(r"FK → ([\w.]+)", c[1])
                tables[cur].append({"col": c[0], "type": c[2], "fk": ref.group(1) if ref else None, "desc": c[4]})
    return tables, groups


def norm_fk(fk):
    if not fk:
        return None
    fk = fk.replace("registry.", "")
    return RENAME.get(fk, snake(fk) if re.match(r"^[A-Z]", fk) else fk)


REGISTRY = {"app_user", "student", "semester", "academic_year", "classroom", "employee", "student_guardian"}


def main():
    old, old_g = parse_old(OLD.read_text(encoding="utf-8"))
    new, new_g = parse_new(NEW.read_text(encoding="utf-8"))
    mapping = {o: RENAME.get(o, snake(o)) for o in old}
    removed = [o for o, n in mapping.items() if n not in new]
    added = [n for n in new if n not in mapping.values()]

    rows = []  # ต่อตารางใหม่หรือเก่า
    for o, n in mapping.items():
        if n not in new:
            rows.append({"kind": "removed", "old": o, "new": None, "group": old_g[o], "diff": None})
            continue
        oc = {COL_RENAME_GLOBAL.get(c["col"], c["col"]): c for c in old[o]}
        nc = {c["col"]: c for c in new[n]}
        add = [c for c in nc if c not in oc]
        rem = [c for c in oc if c not in nc]
        typ = [(c, oc[c]["type"], nc[c]["type"]) for c in nc if c in oc and base_type(oc[c]["type"]) != base_type(nc[c]["type"])]
        fkc = [(c, norm_fk(oc[c]["fk"]), norm_fk(nc[c]["fk"])) for c in nc if c in oc and norm_fk(oc[c]["fk"]) != norm_fk(nc[c]["fk"])]
        changed = bool(add or rem or typ or fkc)
        kind = "renamed" if o in RENAME else ("changed" if changed else "same")
        rows.append({"kind": kind, "old": o, "new": n, "group": new_g[n],
                     "diff": {"add": add, "rem": rem, "typ": typ, "fk": fkc, "changed": changed}})
    for n in added:
        rows.append({"kind": "added", "old": None, "new": n, "group": new_g[n], "diff": None})

    def reg_fks(tabs, norm_name):
        s = set()
        for t, cols in tabs.items():
            for c in cols:
                f = norm_fk(c["fk"])
                if f in REGISTRY:
                    s.add((norm_name(t), COL_RENAME_GLOBAL.get(c["col"], c["col"]), f))
        return s
    old_fk = reg_fks(old, lambda t: mapping[t])
    new_fk = reg_fks(new, lambda t: t)

    write_md(rows, old, new, old_fk, new_fk, removed, added)
    write_drawio(rows)
    print("old", len(old), "new", len(new), "removed", removed, "added", added)
    from collections import Counter
    print(Counter(r["kind"] for r in rows))


KIND_TH = {"removed": "ตัดออก", "added": "เพิ่มใหม่", "renamed": "เปลี่ยนชื่อตาราง",
           "changed": "คอลัมน์เปลี่ยน", "same": "เปลี่ยนแค่รูปแบบชื่อ"}


def diff_lines(d):
    out = []
    if d["add"]:
        out.append("เพิ่ม " + ", ".join(f"`{c}`" for c in d["add"]))
    if d["rem"]:
        out.append("ตัด " + ", ".join(f"`{c}`" for c in d["rem"]))
    for c, a, b in d["typ"]:
        out.append(f"`{c}` ชนิด {a} → {b}")
    for c, a, b in d["fk"]:
        out.append(f"`{c}` FK {a or '-'} → {b or '-'}")
    return out


def write_md(rows, old, new, old_fk, new_fk, removed, added):
    from collections import Counter
    cnt = Counter(r["kind"] for r in rows)
    L = ["# data dict ทีม C · ฉบับเดิม (เล่ม proj1) เทียบฉบับใหม่ (15 ธ.ค. 2569)", "",
         "> สร้างด้วย `materials/tools/erd-overview/compare_team_c_versions.py` (plan 386 ฝั่งเลขา · 2026-12-16) · **ห้ามแก้มือ** รันสคริปต์ใหม่",
         "> ฉบับเดิม: `wiki/erd/data-dict/data-dict-team-c.md` (อ่านจากบท Database Design ในเล่ม proj1 ทีม C · 14 พ.ย.) · ฉบับใหม่: `raw/erd/from-team-c/data-dic-teamC.md` (ทีม C ส่ง 15 ธ.ค.)",
         "> ผังสรุป: `team-c-old-vs-new-2026-12-16.drawio` (1 แท็บต่อกลุ่ม · 8 แท็บ)", "",
         "## 1. สรุปตัวเลข", "",
         f"- ตาราง: เดิม **{len(old)}** → ใหม่ **{len(new)}**",
         f"- คอลัมน์ (ไม่นับแถวข้อบังคับ): เดิม {sum(len(v) for v in old.values())} → ใหม่ {sum(len(v) for v in new.values())}",
         f"- FK ที่ชี้ตาราง `registry` ของทีม B: เดิม {len(old_fk)} → ใหม่ {len(new_fk)} คอลัมน์", "",
         "| ประเภท | จำนวนตาราง | ความหมาย |", "|---|---|---|"]
    for k, mean in [("removed", "มีในเดิม ไม่มีในใหม่"), ("added", "ไม่มีในเดิม"), ("renamed", "ชื่อตารางเปลี่ยนจริง (ไม่ใช่แค่รูปแบบ)"),
                    ("changed", "ชื่อเปลี่ยนแค่รูปแบบ แต่คอลัมน์เพิ่ม/ตัด/ชนิดหรือ FK เปลี่ยน"), ("same", "เปลี่ยนแค่ข้อ 2 (รูปแบบชื่อ · UUID→INTEGER · term_id)")]:
        L.append(f"| {KIND_TH[k]} | {cnt.get(k, 0)} | {mean} |")
    L += ["", "## 2. เปลี่ยนทั้งระบบ (ทุกตาราง · ไม่นับซ้ำในหัวข้อ 4)", "",
          "1. ชื่อตาราง PascalCase → snake_case เช่น `HomeVisit` → `home_visit`",
          "2. PK และ FK ภายในทีม C จาก `UUID` → `INTEGER GENERATED BY DEFAULT AS IDENTITY`",
          "3. FK ภาคเรียน `term_id` → `semester_id`",
          "4. ชนิด `ENUM` ทุกตัว → `VARCHAR(n)` คู่ `CHECK` (ฉบับใหม่หัวข้อ 6 มี 37 ชุด) · VARCHAR มีความยาวกำกับแล้ว เช่น `VARCHAR(50)`",
          "5. เพิ่ม view 5 ตัว (ไม่ใช่ตาราง) · ไม่ join ตาราง `registry`", "",
          "## 3. ตารางที่ตัด · เพิ่ม · เปลี่ยนชื่อ", "",
          "| ประเภท | ฉบับเดิม | ฉบับใหม่ | กลุ่ม |", "|---|---|---|---|"]
    for r in rows:
        if r["kind"] in ("removed", "added", "renamed"):
            g = r["group"][1] if r["group"] else ""
            L.append(f"| {KIND_TH[r['kind']]} | {('`'+r['old']+'`') if r['old'] else '—'} | {('`'+r['new']+'`') if r['new'] else '—'} | {g} |")
    L += ["", "## 4. รายตาราง (เรียงตามกลุ่มของฉบับใหม่)", ""]
    groups = {}
    for r in rows:
        groups.setdefault(r["group"], []).append(r)
    for g in sorted(groups, key=lambda x: (x[0] if x else 99)):
        L += [f"### {'กลุ่ม '+str(g[0])+' ' if g and g[0] < 50 else ''}{g[1] if g else ''}", "",
              "| ตาราง (ใหม่) | เดิม | ประเภท | เปลี่ยนอะไร |", "|---|---|---|---|"]
        for r in groups[g]:
            what = "<br>".join(diff_lines(r["diff"])) if r["diff"] else ""
            if r["kind"] == "removed":
                what = "ตารางนี้ไม่มีแล้ว"
            if r["kind"] == "added":
                what = f"{len(new[r['new']])} คอลัมน์: " + ", ".join(f"`{c['col']}`" for c in new[r['new']])
            if r["kind"] == "same":
                what = "—"
            L.append(f"| {('`'+r['new']+'`') if r['new'] else '—'} | {('`'+r['old']+'`') if r['old'] else '—'} | {KIND_TH[r['kind']]} | {what} |")
        L.append("")
    gone = sorted(old_fk - new_fk)
    came = sorted(new_fk - old_fk)
    L += ["## 5. FK ที่ชี้ตาราง `registry` ของทีม B", "",
          f"เดิม {len(old_fk)} → ใหม่ {len(new_fk)} · ตรงกัน {len(old_fk & new_fk)} · หายไป {len(gone)} · เพิ่มมา {len(came)}", "",
          "**หายไป** (มีในเดิม ไม่มีในใหม่)", ""]
    L += [f"- `{t}.{c}` → `{f}`" for t, c, f in gone] or ["- ไม่มี"]
    L += ["", "**เพิ่มมา** (ไม่มีในเดิม)", ""]
    L += [f"- `{t}.{c}` → `{f}`" for t, c, f in came] or ["- ไม่มี"]
    L.append("")
    OUT_MD.write_text("\n".join(L), encoding="utf-8", newline="\n")


COLORS = {  # fill, stroke
    "removed": ("#f8cecc", "#b85450"),
    "added": ("#d5e8d4", "#82b366"),
    "renamed": ("#e1d5e7", "#9673a6"),
    "changed": ("#fff2cc", "#d6b656"),
    "same": ("#f5f5f5", "#666666"),
}


def page_xml(rows, gno, gname):
    W, GAP, X0, Y0 = 560, 40, 40, 200
    cells_xml = []
    cid = 2

    def add(val, x, y, w, h, style):
        nonlocal cid
        cells_xml.append(f'<mxCell id="g{gno}c{cid}" value="{escape(val, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        cid += 1

    title = f"data dict ทีม C: เดิม (เล่ม proj1) → ใหม่ (15 ธ.ค. 2569) · กลุ่ม {gno} {gname}"
    add(title, X0, 30, 3 * W + 2 * GAP, 60, "text;html=1;fontSize=30;fontStyle=1;align=left;verticalAlign=middle;")
    lx = X0
    for k in ["removed", "added", "renamed", "changed", "same"]:
        f, s = COLORS[k]
        add(KIND_TH[k], lx, 110, 330, 50, f"rounded=1;whiteSpace=wrap;html=1;fillColor={f};strokeColor={s};fontSize=22;")
        lx += 350
    cols = 3
    y_row = Y0
    placed = []
    for r in rows:
        name_new = r["new"] or "—"
        head = f"<b>{name_new}</b>"
        if r["kind"] == "removed":
            head = f"<b><s>{r['old']}</s></b>"
        elif r["old"]:
            head += f"<br><font color=\"#555555\">เดิม {r['old']}</font>"
        lines = []
        if r["kind"] == "removed":
            lines = ["ตารางนี้ไม่มีแล้ว (ใช้ครูประจำชั้นของทีม B แทน)"] if r["old"] == "TeacherResponsibility" else ["ตารางนี้ไม่มีแล้ว"]
        elif r["kind"] == "added":
            lines = ["ตารางใหม่"]
        elif r["diff"]:
            lines = diff_lines(r["diff"]) or ["เปลี่ยนแค่รูปแบบชื่อ"]
        body = "<br>".join("• " + l.replace("`", "") for l in lines)
        val = f"{head}<hr>{body}"
        h = 120 + 34 * max(1, sum(1 + len(l) // 34 for l in lines))
        placed.append((r, val, h))
    # วางเป็นแถวละ 3 กล่อง ความสูงแถว = กล่องสูงสุด
    for start in range(0, len(placed), cols):
        chunk = placed[start:start + cols]
        hmax = max(h for _, _, h in chunk)
        for j, (r, val, h) in enumerate(chunk):
            f, s = COLORS[r["kind"]]
            add(val, X0 + j * (W + GAP), y_row, W, hmax,
                f"rounded=1;whiteSpace=wrap;html=1;fillColor={f};strokeColor={s};fontSize=22;align=left;verticalAlign=top;spacingLeft=14;spacingTop=8;spacingRight=10;")
        y_row += hmax + GAP
    pw, ph = max(3 * W + 2 * GAP, 5 * 350) + 2 * X0, y_row + 20
    tab = escape(f"กลุ่ม {gno} {gname}", {chr(34): "&quot;"})
    return (f'<diagram id="g{gno}" name="{tab}">'
            f'<mxGraphModel dx="1600" dy="900" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{pw}" pageHeight="{ph}" math="0" shadow="0">'
            f'<root><mxCell id="0"/><mxCell id="1" parent="0"/>{"".join(cells_xml)}</root></mxGraphModel></diagram>')


def write_drawio(rows):
    groups = {}
    for r in rows:
        if r["group"] and r["group"][0] in DRAW_GROUPS:
            groups.setdefault(r["group"], []).append(r)
    pages = [page_xml(groups[g], g[0], g[1]) for g in sorted(groups)]
    OUT_DIO.write_text(f'<mxfile host="app.diagrams.net">{"".join(pages)}</mxfile>', encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
