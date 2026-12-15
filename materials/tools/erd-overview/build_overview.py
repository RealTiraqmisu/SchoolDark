"""ผัง ER กองกลางสามทีม (plan 381 ของเลขา · 2026-12-15)

อ่านอย่างเดียว:
  - materials/wiki/erd-by-claude.drawio            แท็บแรก (ER v3 ของทีม B) · ชื่อตาราง + ป้าย merge/ชน
  - materials/raw/erd/from-team-a/data-dict-academic.md   data dictionary ทีม A ฉบับหลัง merge (50 ตาราง · FK → registry.*)
  - materials/wiki/books/team-c-final-proj1.md      Database Design ของทีม C (41 ตาราง)
เขียน:
  - materials/tools/erd-overview/tables.json        ผลกลาง ให้เปิดตรวจได้
  - materials/wiki/erd-overview-3-teams.drawio      ผัง (แท็บ 1 "ภาพรวม")

รันจากราก repo:  python materials/tools/erd-overview/build_overview.py
"""
import html
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[3]
M = ROOT / "materials"
SRC_B = M / "wiki/erd-by-claude.drawio"
SRC_A = M / "raw/erd/from-team-a/data-dict-academic.md"
SRC_C = M / "wiki/books/team-c-final-proj1.md"
OUT_JSON = M / "tools/erd-overview/tables.json"
OUT = M / "wiki/erd-overview-3-teams.drawio"

# สีประจำทีม (AGENTS.md) · พื้นอ่อน / กรอบเข้ม / เส้น
TEAM = {
    "A": {"name": "ทีม A ระบบงานวิชาการ", "schema": "academic", "base": "#2DD4BF", "light": "#CCFBF1", "dark": "#0F766E"},
    "B": {"name": "ทีม B ระบบบริหารข้อมูลหลักและงานทะเบียน", "schema": "registry", "base": "#F87171", "light": "#FEE2E2", "dark": "#B91C1C"},
    "C": {"name": "ทีม C ระบบดูแลช่วยเหลือนักเรียน", "schema": "care", "base": "#FACC15", "light": "#FEF9C3", "dark": "#A16207"},
}

# หมวดของตาราง B (ครบ 57 ตาราง) · เรียงบนลงล่าง ให้หมวดที่ทีมอื่นอ้างอยู่กลางกรอบ
B_CAT = [
    ("รับสมัครนักเรียน", ["admission_round", "admission_course_plan", "exam_room", "application", "applicant_address",
                          "applicant_guardian", "applicant_health", "application_document", "application_status_history"]),
    ("บุคลากร", ["employee", "education", "royal_decoration", "license", "toeic_score", "job_detail", "training",
                 "family_member", "address"]),
    ("บัญชีผู้ใช้และสิทธิ์", ["app_user", "permission", "user_permission", "signatory", "doc_signatory"]),
    ("ทะเบียนนักเรียน", ["student", "student_address", "student_health", "student_guardian", "student_class_history",
                          "student_status_history", "student_document", "classroom", "classroom_homeroom_teacher"]),
    ("ปีการศึกษาและชั้นเรียน", ["academic_year", "semester", "education_stage", "education_level", "study_program",
                                "school_schedule", "school_calendar"]),
    ("อาคารสถานที่", ["school_data", "building", "school_room"]),
    ("ตั้งค่าบุคลากร", ["staff_type", "position", "department", "position_staff_type", "shift", "staff_work_time"]),
    ("ตั้งค่าระบบ", ["system_setting", "field_definition", "student_column_setting", "email_template", "activity_log"]),
    ("ข้อมูลอ้างอิงที่อยู่", ["country", "province", "district", "sub_district"]),
]
# ตาราง C ที่ชนกับตาราง B (จากป้าย ⚠️ ในแท็บ v3) · ยังไม่ได้ตกลง
C_CONFLICT = {
    "TeacherResponsibility": "classroom_homeroom_teacher",
    "ParentStudentLink": "student_guardian",
    "Notification": "email_template",
    "FileObject": "student_document",
    "ChangeLog": "activity_log",
}
B_CONFLICT = {v: k for k, v in C_CONFLICT.items()}
SKIP_EDGE = {"app_user"}  # แทบทุกตารางอ้าง ไม่วาดเส้น เขียนเหตุผลในกล่องคำอธิบาย


def clean(s):
    return re.sub(r"<[^>]+>", "", html.unescape(s or "")).strip()


def load_b():
    d = ET.parse(SRC_B).getroot().findall("diagram")[0]
    cells = list(d.iter("mxCell"))
    by = {c.get("id"): c for c in cells}
    out = []
    for c in cells:
        st = c.get("style") or ""
        i = c.get("id") or ""
        if "shape=table;" in st and not i.startswith("v3-old-") and "-ex-" not in i:
            note = by.get(i + "-mergenote")
            out.append({"name": clean(c.get("value")), "merge": clean(note.get("value")) if note is not None else ""})
    return out


def load_a():
    tables, cat = [], None
    for line in SRC_A.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^### กลุ่ม (\d+) (.+?) \(\d+ ตาราง\)", line)
        if m:
            cat = m.group(2).strip()
            continue
        m = re.match(r"^#### [\d.]+ `(\w+)`", line)
        if m:
            tables.append({"name": m.group(1), "category": cat, "fks": []})
            continue
        m = re.match(r"^\| (\w+) \| [^|]*FK → registry\.(\w+)", line)
        if m and tables:
            tables[-1]["fks"].append({"col": m.group(1), "target": m.group(2)})
    return tables


def load_c():
    lines = SRC_C.read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("## การออกแบบฐานข้อมูล"))
    end = next(i for i, l in enumerate(lines) if i > start and l.startswith("# "))
    tables, cat, cur = [], None, None
    for l in lines[start:end]:
        m = re.match(r"^#### (?:ส่วน)?(.+?) \(", l)
        if m:
            cat = m.group(1).strip()
            continue
        if l.startswith('<div id="tab:dd-'):
            cur = {"name": None, "category": cat, "fks": [], "internal": []}
            tables.append(cur)
            continue
        m = re.search(r"Data Dictionary ของตาราง (\w+)", l)
        if m and cur is not None and cur["name"] is None:
            cur["name"] = m.group(1)
            continue
        m = re.match(r"^\| (\w+) \|[^|]*\| [^|]*FK \$`\\rightarrow`\$ (\w+)", l)
        if m and cur is not None:
            cur["fks"].append({"col": m.group(1), "target": m.group(2)})
    names = {t["name"] for t in tables}
    for t in tables:
        t["internal"] = [f for f in t["fks"] if f["target"] in names]
        t["fks"] = [f for f in t["fks"] if f["target"] not in names]
        t["conflict"] = C_CONFLICT.get(t["name"])
    return tables


class Doc:
    def __init__(self):
        self.cells = []
        self.n = 0

    def nid(self, p):
        self.n += 1
        return f"{p}-{self.n}"

    def box(self, x, y, w, h, value, style, parent="1", id_=None):
        i = id_ or self.nid("v")
        self.cells.append(f'<mxCell id="{i}" value="{escape(value, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="{parent}">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def edge(self, s, t, style, pts=()):
        i = self.nid("e")
        arr = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts)
        geo = f'<mxGeometry relative="1" as="geometry"><Array as="points">{arr}</Array></mxGeometry>' if pts else '<mxGeometry relative="1" as="geometry"/>'
        self.cells.append(f'<mxCell id="{i}" style="{style}" edge="1" parent="1" source="{s}" target="{t}">{geo}</mxCell>')
        return i


FONT = ""
TW, TH, GAP = 250, 24, 6
GUTTER = 760          # ระยะระหว่างกรอบ A–B และ B–C (ทางเดินเส้น)


def title_html(t):
    return (f"ทีม {t} · schema {TEAM[t]['schema']}<br>"
            f"<span style=\"font-size:13px;font-weight:normal\">{TEAM[t]['name'][6:]}</span>")


def frame_style(t):
    return (f"rounded=1;arcSize=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor={TEAM[t]['dark']};strokeWidth=3;"
            f"verticalAlign=top;align=left;spacingLeft=14;spacingTop=8;fontSize=22;fontStyle=1;container=1;{FONT}")


def cat_style(t):
    return (f"rounded=1;arcSize=3;whiteSpace=wrap;html=1;fillColor={TEAM[t]['light']};strokeColor={TEAM[t]['dark']};"
            f"verticalAlign=top;align=left;spacingLeft=10;spacingTop=4;fontSize=14;fontStyle=1;container=1;{FONT}")


def table_style(t, warn=False, strong=False):
    fill = TEAM[t]["light"] if strong else "#ffffff"
    st = (f"rounded=0;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={TEAM[t]['dark']};fontSize=13;"
          f"{'fontStyle=1;' if strong else ''}{FONT}")
    if warn:
        st += "strokeColor=#DC2626;dashed=1;strokeWidth=2;"
    return st


def layout_frame(d, team, x0, cats, heights, label_of, warn_of, strong_of, y_shift=0):
    """cats = [(ชื่อหมวด, [ชื่อตาราง])] · คืน (frame id, {ชื่อตาราง: (id, x, y, w, h) absolute}, ความสูงกรอบ)"""
    W = TW + 40
    y, inner = 90, []
    for cname, names in cats:
        h = 34 + sum(heights.get(n, TH) + GAP for n in names) + 6
        inner.append((cname, names, y, h))
        y += h + 14
    H = y + 10
    fid = d.box(x0, y_shift, W + 20, H, title_html(team), frame_style(team))
    pos = {}
    for cname, names, cy, h in inner:
        cid = d.box(10, cy, W, h, f"{cname}  ({len(names)} ตาราง)", cat_style(team), parent=fid)
        ty = 34
        for n in names:
            th = heights.get(n, TH)
            tid = d.box(20, ty, TW, th, label_of(n), table_style(team, warn_of(n), strong_of(n)), parent=cid)
            pos[n] = (tid, x0 + 10 + 20, y_shift + cy + ty, TW, th)
            ty += th + GAP
    return fid, pos, H


def group_cats(tables):
    cats = []
    for t in tables:
        if not cats or cats[-1][0] != t["category"]:
            cats.append((t["category"], []))
        cats[-1][1].append(t["name"])
    return cats


def build_tab1(A, B, C):
    d = Doc()
    b_names = {t["name"] for t in B}
    flat = [n for _, ns in B_CAT for n in ns]
    assert sorted(flat) == sorted(b_names), (set(flat) ^ b_names)
    merged_a = {t["name"] for t in B if "merge A" in t["merge"]}

    # คู่ FK ข้ามทีม (ไม่ซ้ำ) · ไม่รวม app_user
    pairs = {"A": [], "C": []}
    for team, tables in (("A", A), ("C", C)):
        for t in tables:
            for tg in dict.fromkeys(f["target"] for f in t["fks"]):
                if tg not in SKIP_EDGE:
                    assert tg in b_names, (t["name"], tg)
                    pairs[team].append((t["name"], tg))
    # ความสูงกล่อง: พอให้หัวลูกศรหลายเส้นไม่ทับกัน
    hb = {}
    for team in "AC":
        for _, tg in pairs[team]:
            hb.setdefault(tg, {"A": 0, "C": 0})[team] += 1
    b_height = {n: max(TH, 12 * max(c.values()) + 8) for n, c in hb.items()}
    a_out = {}
    for s_, _ in pairs["A"]:
        a_out[s_] = a_out.get(s_, 0) + 1
    c_out = {}
    for s_, _ in pairs["C"]:
        c_out[s_] = c_out.get(s_, 0) + 1
    a_height = {n: max(TH, 12 * k + 8) for n, k in a_out.items()}
    c_height = {n: max(TH, 12 * k + 8) for n, k in c_out.items()}

    xa, xb = 0, TW + 60 + GUTTER
    xc = xb + TW + 60 + GUTTER
    c_conf = {t["name"] for t in C if t.get("conflict")}
    fa, pa, ha = layout_frame(d, "A", xa, group_cats(A), a_height, lambda n: n, lambda n: False, lambda n: False)
    fc, pc, hc = layout_frame(d, "C", xc, group_cats(C), c_height, lambda n: ("⚠️ " if n in c_conf else "") + n,
                              lambda n: n in c_conf, lambda n: False)

    def b_label(n):
        lab = ("⚠️ " if n in B_CONFLICT else "") + n
        if n in merged_a:
            lab += "<br><span style=\"font-size:10px;font-weight:normal\">ใช้ร่วมกับทีม A</span>"
        if n in SKIP_EDGE:
            lab += "<br><span style=\"font-size:10px;font-weight:normal\">ทุกทีมอ้าง (ผู้บันทึก/ผู้อนุมัติ) · ไม่วาดเส้น</span>"
        return lab

    bh2 = dict(b_height)
    for n in b_names:
        extra = (14 if n in merged_a else 0) + (14 if n in SKIP_EDGE else 0)
        if extra:
            bh2[n] = max(bh2.get(n, TH), TH + extra)
    # กรอบ B วางให้กลางแนวตั้งตรงกับกลางกรอบ A/C
    _tmp = Doc()
    _, _, hb_total = layout_frame(_tmp, "B", xb, B_CAT, bh2, b_label, lambda n: False, lambda n: False)
    H = max(ha, hc, hb_total)
    b_shift = (max(ha, hc) - hb_total) / 2
    fb, pb, _ = layout_frame(d, "B", xb, B_CAT, bh2, b_label, lambda n: n in B_CONFLICT,
                             lambda n: n in hb or n in SKIP_EDGE, y_shift=b_shift)

    # วาดเส้น
    n_edges = 0
    for team, src_pos in (("A", pa), ("C", pc)):
        es = pairs[team]
        # จุดออก: เรียงตามเป้าหมายในกล่องต้นทาง
        by_src, by_tg = {}, {}
        for s_, tg in es:
            by_src.setdefault(s_, []).append(tg)
            by_tg.setdefault(tg, []).append(s_)
        for k in by_src:
            by_src[k].sort(key=lambda tg: pb[tg][2])
        for k in by_tg:
            by_tg[k].sort(key=lambda s_: src_pos[s_][2])
        info = []
        for s_, tg in es:
            _, sx, sy0, sw, sh = src_pos[s_]
            _, tx, ty0, tw, th = pb[tg]
            i = by_src[s_].index(tg)
            sy = sy0 + sh * (i + 1) / (len(by_src[s_]) + 1)
            j = by_tg[tg].index(s_)
            ty = ty0 + th * (j + 1) / (len(by_tg[tg]) + 1)
            info.append([s_, tg, sy, ty])
        # ทางเดินแนวตั้ง: ลงข้างล่าง → ต้นทางบนกว่าได้ช่องใกล้ B · ขึ้นข้างบน → ต้นทางล่างกว่าได้ช่องใกล้ B
        down = sorted([e for e in info if e[2] <= e[3]], key=lambda e: -e[2])
        up = sorted([e for e in info if e[2] > e[3]], key=lambda e: e[2])
        order = down + up        # ลำดับจากฝั่งต้นทาง → ฝั่ง B
        n = len(order)
        lo = (xa + TW + 80 + 40) if team == "A" else (xc - 40)
        hi = (xb - 40) if team == "A" else (xb + TW + 60 + 40)
        for k, (s_, tg, sy, ty) in enumerate(order):
            f = (k + 1) / (n + 1)
            lane = lo + (hi - lo) * f
            sid, sx, sy0, sw, sh = src_pos[s_]
            tid, tx, ty0, tw, th = pb[tg]
            st = (f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=ERmandOne;startArrow=none;endSize=8;"
                  f"strokeColor={TEAM[team]['dark']};strokeWidth=1.5;"
                  f"exitX={1 if team == 'A' else 0};exitY={(sy - sy0) / sh:.4f};exitDx=0;exitDy=0;exitPerimeter=0;"
                  f"entryX={0 if team == 'A' else 1};entryY={(ty - ty0) / th:.4f};entryDx=0;entryDy=0;entryPerimeter=0;")
            d.edge(sid, tid, st, [(round(lane), round(sy, 1)), (round(lane), round(ty, 1))])
            n_edges += 1

    ly = max(ha, hc, b_shift + hb_total) + 40
    conf = " · ".join(f"{c} ↔ {b}" for c, b in C_CONFLICT.items())
    legend = (
        "<b>อ่านผังนี้ยังไง</b><br>"
        f"• กรอบใหญ่ = ทีม / schema · กรอบย่อย = หมวดตาราง · กล่อง = ชื่อตาราง (ครบทุกตาราง: A {len(A)} · B {len(B)} · C {len(C)})<br>"
        "• เส้น 1 เส้น = ตารางของทีม A หรือ C มี FK อ้างตาราง B ตัวนั้น (FK ข้าม schema) · สีเส้นตามทีมที่อ้าง · กล่อง B พื้นสีคือตารางที่ทีมอื่นอ้าง<br>"
        "• <b>ไม่วาดเส้นไป app_user</b> เพราะตารางเกือบทุกตัวของ A และ C อ้างเป็นผู้บันทึก/ผู้อนุมัติ ถ้าวาดจะเพิ่มอีกราว 70 เส้นจนอ่านเส้นอื่นไม่ออก · "
        "ทีม C อ้างครูผ่าน app_user ส่วนทีม A อ้างครูผ่าน employee<br>"
        "• ตารางที่ merge กันแล้วอยู่ฝั่ง B ที่เดียว (ป้าย \"ใช้ร่วมกับทีม A\") = ทีมอื่นใช้ตารางของ B เป็นหลัก<br>"
        f"• ⚠️ กรอบแดงประ = ตาราง C กับตาราง B ที่ชนกันและยังไม่ได้ตกลง: {conf}<br>"
        "• FK ภายในทีมดูแท็บรายละเอียดของแต่ละทีม · ที่มา: แท็บ v3 ของ erd-by-claude.drawio · raw/erd/from-team-a/data-dict-academic.md · "
        "เล่มทีม C บท Database Design · สร้างด้วย tools/erd-overview/build_overview.py"
    )
    d.box(0, ly, xc + TW + 80, 170, legend,
          f"text;html=1;whiteSpace=wrap;align=left;verticalAlign=top;fontSize=15;spacing=12;strokeColor=#999999;fillColor=#fafafa;rounded=1;{FONT}")
    return d, n_edges, pairs


def main():
    # แท็บ 1 นายจัดเส้นเองแล้ว (2026-12-15) + เส้นดำคู่ชน · ห้ามเขียนทับ
    if OUT.exists() and 'host="build_overview.py"' not in OUT.read_text(encoding="utf-8")[:300] and "--force" not in sys.argv:
        print("หยุด: ผังถูกแก้มือแล้ว (host ไม่ใช่ build_overview.py) · สคริปต์ไม่เขียนทับ · ใช้ --force ถ้าตั้งใจสร้างใหม่ทั้งไฟล์")
        return 1
    B = load_b()
    A = load_a()
    C = load_c()
    assert len(A) == 50, len(A)
    assert len(C) == 41 and all(t["name"] for t in C), len(C)
    assert len(B) == 57, len(B)
    OUT_JSON.write_text(json.dumps({"A": A, "B": B, "C": C}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    d, n_edges, pairs = build_tab1(A, B, C)
    xml = ('<mxfile host="build_overview.py" pages="1">'
           '<diagram id="ov-1" name="ภาพรวม"><mxGraphModel grid="1" gridSize="10" page="0" pageScale="1"><root>'
           '<mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(d.cells) + '</root></mxGraphModel></diagram></mxfile>')
    root = ET.fromstring(xml)
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(OUT, encoding="utf-8", xml_declaration=False)
    print("A", len(A), "| B", len(B), "| C", len(C), "| edges", n_edges, "(A", len(pairs["A"]), "· C", len(pairs["C"]), ")")
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    sys.exit(main())
