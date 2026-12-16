"""data dict ทีม A / ทีม C · ฉบับเต็ม + ฉบับย่อ (plan 381 ของเลขา · 2026-12-15)

ฉบับเต็ม = ทุกตาราง ทุกคอลัมน์ รูปแบบเดียวกันทุกทีม · ฉบับย่อ (-short) = ดูไว ไม่เปลือง token

เก็บแค่ 2 อย่างที่ทีม B ต้องรู้:
  1. คอลัมน์ FK ของทีมนั้นที่ชี้มาตาราง registry (เปลี่ยน PK / ลบตารางเรา กระทบใคร)
  2. คอลัมน์ครบของตารางที่ยังชนกับตารางเรา (ไว้เทียบตอนตกลง)
คอลัมน์อื่นของทีมนั้นไม่คัดลอก ดูไฟล์ต้นทางของทีมนั้นเอง

อ่านอย่างเดียว:
  - materials/raw/erd/from-team-a/data-dict-academic.md   (ไฟล์ล่าสุดที่ทีม A ส่งมา)
  - materials/wiki/books/team-c-final-proj1.md            (ทีม C ยังไม่ได้ส่งไฟล์แยก · ใช้บท Database Design ในเล่ม)
เขียน:
  - materials/wiki/erd/data-dict/data-dict-team-a.md · data-dict-team-a-short.md
  - materials/wiki/erd/data-dict/data-dict-team-c.md · data-dict-team-c-short.md

ทีม A / C ส่งไฟล์ใหม่ → วางใน materials/raw/erd/from-team-a/ หรือ from-team-c/ → แก้ SRC_A / SRC_C ข้างล่าง → รัน
รันจากราก repo:  python materials/tools/erd-overview/build_team_dicts.py
"""
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
M = ROOT / "materials"
SRC_A = M / "raw/erd/from-team-a/data-dict-academic.md"
SRC_C = M / "wiki/books/team-c-final-proj1.md"
OUT = M / "wiki/erd/data-dict"
B_NAMES = None  # เติมตอนรันจากไฟล์ data-dict-team-b.md

# ตาราง C ที่ชนกับตาราง B และยังไม่ได้ตกลง (ตรงกับเส้นดำในผัง erd-overview-3-teams.drawio)
C_CONFLICT = {
    "TeacherResponsibility": "classroom_homeroom_teacher",
    "ParentStudentLink": "student_guardian",
    "Notification": "email_template",
    "FileObject": "student_document",
    "ChangeLog": "activity_log",
}


def mtime(p):
    return datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M")


def cell(s):
    return s.replace("|", "\\|").strip()


def b_names():
    t = (OUT / "data-dict-team-b.md").read_text(encoding="utf-8")
    return set(re.findall(r"^#### \d+\. (\w+)", t, re.M))


def parse_a():
    """คืน [(กลุ่ม, ตาราง, [(ฟิลด์, คีย์, ชนิด, null, คำอธิบาย, เป้า)])] เฉพาะ FK → registry.*"""
    out, grp, cur = [], None, None
    for l in SRC_A.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^### กลุ่ม \d+ (.+?) \(\d+ ตาราง\)", l)
        if m:
            grp = m.group(1).strip()
            continue
        m = re.match(r"^#### [\d.]+ `(\w+)`", l)
        if m:
            cur = (grp, m.group(1), [])
            out.append(cur)
            continue
        m = re.match(r"^\| (\w+) \| ([^|]*FK → registry\.(\w+)[^|]*) \| ([^|]*) \| ([^|]*) \| (.*) \|\s*$", l)
        if m and cur:
            cur[2].append((m.group(1), m.group(2).strip(), m.group(4).strip(), m.group(5).strip(), m.group(6).strip(), m.group(3)))
    return out


def parse_c():
    """คืน [(ส่วน, ตาราง, [(ฟิลด์, ชนิด, ข้อจำกัด, คำอธิบาย)])] ทุกคอลัมน์"""
    lines = SRC_C.read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("## การออกแบบฐานข้อมูล"))
    end = next(i for i, l in enumerate(lines) if i > start and l.startswith("# "))
    out, sec, cur = [], None, None
    for l in lines[start:end]:
        m = re.match(r"^#### (?:ส่วน)?(.+?) \(", l)
        if m:
            sec = m.group(1).strip()
            continue
        if l.startswith('<div id="tab:dd-'):
            cur = [sec, None, []]
            out.append(cur)
            continue
        m = re.search(r"Data Dictionary ของตาราง (\w+)", l)
        if m and cur and cur[1] is None:
            cur[1] = m.group(1)
            continue
        m = re.match(r"^\| (\w+) \| ([^|]*) \| ([^|]*) \| (.*) \|\s*$", l)
        if m and cur and not l.startswith("| **"):
            cons = m.group(3).replace("$`\\rightarrow`$", "→").replace("\\-", "").strip()
            cur[2].append((m.group(1), m.group(2).strip(), cons, m.group(4).strip()))
    return out


HEAD = """**อัปเดตล่าสุด:** {today} · ต้นทาง: `{src}` บันทึกล่าสุด {src_t}

> **ฉบับย่อ** · เก็บแค่ที่ทีม B ต้องรู้: (1) คอลัมน์ FK ที่ชี้มาตาราง `registry` ของเรา (2) คอลัมน์ครบของตารางที่ยังชนกับเรา
> อยากดูทุกตารางทุกคอลัมน์ → ฉบับเต็ม `{full}` · ไฟล์ต้นทางของทีม: `{src}`
> สร้างด้วย `materials/tools/erd-overview/build_team_dicts.py` เมื่อ {today} · **ห้ามแก้มือ** · ทีมนี้แก้ตาราง → ส่งไฟล์ใหม่มาที่ `{raw}` แล้วรันสคริปต์ (ดู `README.md`)
"""


def write_a(today, bn):
    data = parse_a()
    assert len(data) == 50, len(data)
    fks = [(g, t, r) for g, t, rows in data for r in rows]
    by_target = {}
    for g, t, r in fks:
        by_target.setdefault(r[5], []).append(f"`{t}.{r[0]}`")
    missing = sorted(set(by_target) - bn)
    o = ["# Data Dictionary ทีม A · schema `academic` (ระบบงานวิชาการ) — ฉบับย่อ: ส่วนที่อ้างทีม B", ""]
    o.append(HEAD.format(src=SRC_A.relative_to(ROOT).as_posix(), today=today, raw="materials/raw/erd/from-team-a/", src_t=mtime(SRC_A), full="data-dict-team-a.md"))
    o.append(f"ทีม A มี {len(data)} ตาราง · {len({t for _, t, _ in fks})} ตารางมี FK มาหาเรา รวม {len(fks)} คอลัมน์ · "
             "ตารางที่ชนกับเรา: **ไม่มีแล้ว** (merge ครบ ใช้ตารางทีม B เป็นหลัก)")
    o.append("")
    if missing:
        o.append(f"> ⚠️ FK ชี้ตารางที่ไม่มีใน registry: {', '.join(missing)}")
        o.append("")
    o.append("## 1. ตารางของเราที่ทีม A อ้าง")
    o.append("")
    o.append("| ตาราง registry | จำนวนคอลัมน์ที่อ้าง | อ้างจาก |")
    o.append("|---|---|---|")
    for tg in sorted(by_target, key=lambda k: -len(by_target[k])):
        o.append(f"| `{tg}` | {len(by_target[tg])} | {', '.join(by_target[tg])} |")
    o.append("")
    o.append("## 2. คอลัมน์ FK ของทีม A ที่ชี้มาหาเรา (เรียงตามกลุ่มของทีม A)")
    cur = None
    for g, t, rows in data:
        if not rows:
            continue
        if g != cur:
            o += ["", f"### {g}", "", "| ตาราง | ฟิลด์ | คีย์ | ชนิด | Null | คำอธิบาย |", "|---|---|---|---|---|---|"]
            cur = g
        for f, k, typ, nl, desc, _ in rows:
            o.append(f"| `{t}` | {f} | {cell(k)} | {cell(typ)} | {nl} | {cell(desc)} |")
    o.append("")
    (OUT / "data-dict-team-a-short.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
    return len(data), len(fks), missing


def write_c(today, bn):
    data = parse_c()
    assert len(data) == 41 and all(t for _, t, _ in data), len(data)
    names = {t for _, t, _ in data}
    fks = []
    for s, t, rows in data:
        for f, typ, cons, desc in rows:
            m = re.search(r"FK → (\w+)", cons)
            if m and m.group(1) not in names:
                fks.append((s, t, f, typ, cons, desc, m.group(1)))
    by_target = {}
    for s, t, f, *_rest, tg in fks:
        by_target.setdefault(tg, []).append(f"`{t}.{f}`")
    missing = sorted(set(by_target) - bn)
    o = ["# Data Dictionary ทีม C · schema `care` (ระบบดูแลช่วยเหลือนักเรียน) — ฉบับย่อ: ส่วนที่อ้างทีม B", ""]
    o.append(HEAD.format(src=SRC_C.relative_to(ROOT).as_posix() + " บท การออกแบบฐานข้อมูล", today=today,
                         raw="materials/raw/erd/from-team-c/", src_t=mtime(SRC_C), full="data-dict-team-c.md"))
    o.append("> ทีม C ยังไม่ได้ส่ง data dict แยก ไฟล์นี้อ่านจากเล่ม proj1 ของทีม C · ทีม C ใช้ชื่อตารางแบบ PascalCase และ PK เป็น UUID "
             "(ต่างจากข้อตกลงของเรา ยังไม่ได้คุย)")
    o.append("")
    o.append(f"ทีม C มี {len(data)} ตาราง · {len({x[1] for x in fks})} ตารางมี FK มาหาเรา รวม {len(fks)} คอลัมน์ · "
             f"ตารางที่ชนกับเรา **ยังไม่ได้ตกลง {len(C_CONFLICT)} คู่** (หัวข้อ 3)")
    o.append("")
    if missing:
        o.append(f"> ⚠️ FK ชี้ตารางที่ไม่มีใน registry: {', '.join(missing)}")
        o.append("")
    o.append("## 1. ตารางของเราที่ทีม C อ้าง")
    o.append("")
    o.append("| ตาราง registry | จำนวนคอลัมน์ที่อ้าง | อ้างจาก |")
    o.append("|---|---|---|")
    for tg in sorted(by_target, key=lambda k: -len(by_target[k])):
        o.append(f"| `{tg}` | {len(by_target[tg])} | {', '.join(by_target[tg])} |")
    o.append("")
    o.append("หมายเหตุ: ทีม C เรียกภาคเรียนว่า `term_id` (FK → `semester`) · อ้างครูผ่าน `app_user` ไม่ใช่ `employee`")
    o.append("")
    o.append("## 2. คอลัมน์ FK ของทีม C ที่ชี้มาหาเรา (เรียงตามส่วนของทีม C)")
    cur = None
    for s, t, f, typ, cons, desc, tg in fks:
        if s != cur:
            o += ["", f"### {s}", "", "| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |", "|---|---|---|---|---|"]
            cur = s
        o.append(f"| `{t}` | {f} | {cell(typ)} | {cell(cons)} | {cell(desc)} |")
    o.append("")
    o.append("## 3. ⚠️ ตารางที่ยังชนกับเรา (คอลัมน์ครบ ไว้เทียบตอนตกลง)")
    o.append("")
    o.append("แต่ละคู่มีเส้นดำโยงกันในผัง `materials/wiki/erd-overview-3-teams.drawio` · ตกลงได้แล้ว → แก้ป้ายในผัง ER v3 · ลบเส้นดำ · ลบคู่นั้นออกจาก `C_CONFLICT` ในสคริปต์")
    rows_of = {t: rows for _, t, rows in data}
    for ct, bt in C_CONFLICT.items():
        o += ["", f"### `{ct}` ↔ `{bt}` ของเรา", "",
              f"> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `{bt}` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร", "",
              "| ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |", "|---|---|---|---|"]
        for f, typ, cons, desc in rows_of[ct]:
            o.append(f"| {f} | {cell(typ)} | {cell(cons)} | {cell(desc)} |")
    o.append("")
    (OUT / "data-dict-team-c-short.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
    return len(data), len(fks), missing


FULL_HEAD = """**อัปเดตล่าสุด:** {today} · ต้นทาง: `{src}` บันทึกล่าสุด {src_t}

> **ฉบับเต็ม** · ทุกตาราง ทุกคอลัมน์ของทีม {team} จัดรูปแบบเดียวกับไฟล์ทีม B · ดูไวแค่ส่วนที่อ้างเรา → `{short}`
> สร้างด้วย `materials/tools/erd-overview/build_team_dicts.py` · **ห้ามแก้มือ** · ทีมนี้แก้ตาราง → ส่งไฟล์ใหม่มาที่ `{raw}` แล้วรันสคริปต์ (ดู `README.md`)
> ช่องที่ชี้ตารางของเรา (registry) ทำตัวหนา
"""


def parse_a_full():
    """[(กลุ่ม, ตาราง, คำอธิบาย, [(ฟิลด์, คีย์, ชนิด, null, คำอธิบาย)])]"""
    out, grp, cur, on = [], None, None, False
    for l in SRC_A.read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            on = l.startswith("## 4.")
            continue
        if not on:
            continue
        m = re.match(r"^### กลุ่ม \d+ (.+?) \(\d+ ตาราง\)", l)
        if m:
            grp = m.group(1).strip()
            continue
        m = re.match(r"^#### [\d.]+ `(\w+)`(?: — (.*))?", l)
        if m:
            cur = (grp, m.group(1), (m.group(2) or "").strip(), [])
            out.append(cur)
            continue
        if cur and l.startswith("| ") and not l.startswith("| Column Name") and not l.startswith("|---"):
            parts = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(parts) >= 5:
                cur[3].append(tuple(parts[:4]) + (" | ".join(parts[4:]),))
    return out


def write_a_full(today):
    data = parse_a_full()
    assert len(data) == 50, len(data)
    o = ["# Data Dictionary ทีม A · schema `academic` (ระบบงานวิชาการ) — ฉบับเต็ม", ""]
    o.append(FULL_HEAD.format(today=today, src=SRC_A.relative_to(ROOT).as_posix(), src_t=mtime(SRC_A), team="A",
                              short="data-dict-team-a-short.md", raw="materials/raw/erd/from-team-a/"))
    o.append(f"ทีม A มี {len(data)} ตาราง · {sum(len(r) for *_, r in data)} แถว (รวมแถวข้อบังคับ UK/CHECK)")
    o.append("")
    o.append("## 1. รายชื่อตาราง")
    o.append("")
    o.append("| # | ตาราง | กลุ่ม | คำอธิบาย |")
    o.append("|---|---|---|---|")
    for i, (g, t, d, _) in enumerate(data, 1):
        o.append(f"| {i} | `{t}` | {g} | {cell(d)} |")
    o.append("")
    o.append("## 2. พจนานุกรมข้อมูล")
    cur = None
    for i, (g, t, d, rows) in enumerate(data, 1):
        if g != cur:
            o += ["", f"### {g}"]
            cur = g
        o += ["", f"#### {i}. {t}", ""]
        if d:
            o += [d, ""]
        o += ["| Column | Key | Type | Null | Description |", "| --- | --- | --- | --- | --- |"]
        for f, k, typ, nl, desc in rows:
            if "registry." in k:
                k = f"**{k}**"
            o.append(f"| {f} | {k} | {typ} | {nl} | {desc} |")
    o.append("")
    (OUT / "data-dict-team-a.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
    return len(data)


def write_c_full(today, bn):
    data = parse_c()
    names = {t for _, t, _ in data}
    o = ["# Data Dictionary ทีม C · schema `care` (ระบบดูแลช่วยเหลือนักเรียน) — ฉบับเต็ม", ""]
    o.append(FULL_HEAD.format(today=today, src=SRC_C.relative_to(ROOT).as_posix() + " บท การออกแบบฐานข้อมูล", src_t=mtime(SRC_C),
                              team="C", short="data-dict-team-c-short.md", raw="materials/raw/erd/from-team-c/"))
    o.append("> ทีม C ยังไม่ได้ส่ง data dict แยก ไฟล์นี้อ่านจากเล่ม proj1 ของทีม C · ทีม C ใช้ชื่อตาราง PascalCase · PK เป็น UUID · "
             "เรียกภาคเรียนว่า `term_id` (ต่างจากข้อตกลงของเรา ยังไม่ได้คุย)")
    o.append("")
    o.append(f"ทีม C มี {len(data)} ตาราง · {sum(len(r) for *_, r in data)} คอลัมน์ · ⚠️ = ตารางที่ยังชนกับตารางของเรา")
    o.append("")
    o.append("## 1. รายชื่อตาราง")
    o.append("")
    o.append("| # | ตาราง | ส่วน | ชนกับตารางเรา |")
    o.append("|---|---|---|---|")
    for i, (s_, t, _) in enumerate(data, 1):
        o.append(f"| {i} | `{t}`{' ⚠️' if t in C_CONFLICT else ''} | {s_} | {'`' + C_CONFLICT[t] + '`' if t in C_CONFLICT else ''} |")
    o.append("")
    o.append("## 2. พจนานุกรมข้อมูล")
    cur = None
    for i, (s_, t, rows) in enumerate(data, 1):
        if s_ != cur:
            o += ["", f"### {s_}"]
            cur = s_
        o += ["", f"#### {i}. {t}", ""]
        if t in C_CONFLICT:
            o += [f"> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `{C_CONFLICT[t]}` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร", ""]
        o += ["| Column | Type | Constraint | Description |", "| --- | --- | --- | --- |"]
        for f, typ, cons, desc in rows:
            m = re.search(r"FK → (\w+)", cons)
            if m and m.group(1) not in names:
                cons = f"**{cell(cons)}**"
            else:
                cons = cell(cons)
            o.append(f"| {f} | {cell(typ)} | {cons} | {cell(desc)} |")
    o.append("")
    (OUT / "data-dict-team-c.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
    return len(data)


def main():
    today = datetime.date.today().isoformat()
    bn = b_names()
    assert len(bn) == 57, len(bn)
    print("A tables/fk cols/missing:", write_a(today, bn))
    print("C tables/fk cols/missing:", write_c(today, bn))
    print("full A:", write_a_full(today), "| full C:", write_c_full(today, bn))


if __name__ == "__main__":
    sys.exit(main())
