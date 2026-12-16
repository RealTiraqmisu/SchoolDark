"""แท็บ 2–4 "รายละเอียด ทีม A / B / C" ของผังภาพรวมสามทีม (plan 381 ของเลขา · 2026-12-16)

ใส่หรือแทนเฉพาะแท็บชื่อ "รายละเอียด ทีม X" ใน materials/wiki/erd-overview-3-teams.drawio
**ไม่แตะแท็บ 1 "ภาพรวม"** (นายจัดเส้นเองแล้ว)
แต่ละแท็บ: ตารางทุกตัวของทีมนั้น จัดเป็นคอลัมน์ตามหมวด · เส้น FK ภายในทีม (สีทีม) ·
ตาราง B ที่ทีมนั้นอ้างเป็นกล่องเทาด้านขวา (เส้นเทาประ) · ไม่วาดเส้นไป app_user

ถ้านายจัดเส้นในแท็บไหนแล้ว สคริปต์จะไม่ทับแท็บนั้น (ดูจากป้าย host ของแท็บ) เว้นแต่ใส่ --force
รันจากราก repo:  python materials/tools/erd-overview/build_detail_tabs.py
"""
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import build_overview as ov  # noqa: E402
import erd_v3_registry_dict as rd  # noqa: E402

GEN_MARK = "generated-by=build_detail_tabs.py"  # ใส่ใน style ของกล่องชื่อแท็บ · ถ้าหายแปลว่าถูกแก้มือ
COLGAP = 150
TW, TH, GAP = 250, 24, 6


def internal_a():
    """{ตาราง: [เป้าภายใน]} จาก data dict ทีม A (FK ที่ไม่ใช่ registry.)"""
    out, cur, on = {}, None, False
    for l in ov.SRC_A.read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            on = l.startswith("## 4.")
            continue
        if not on:
            continue
        m = re.match(r"^#### [\d.]+ `(\w+)`", l)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        if cur and l.startswith("| "):
            parts = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(parts) >= 2 and parts[0]:
                for tg in re.findall(r"FK → (?!registry\.)(\w+)", parts[1]):
                    if tg != cur or True:
                        out[cur].append(tg)
    return out


def internal_b(B_names):
    v3 = rd.base.load_v3()[0]
    names = {t["name"] for t in v3}
    out = {}
    for t in v3:
        out[t["name"]] = []
        for c in t["cols"]:
            if c["key"] == "FK":
                tg = rd.fk_target(c["name"], names)
                if tg:
                    out[t["name"]].append(tg)
    return out


def build_tab(team, cats, internal, cross, legend_extra):
    """คอลัมน์เดียวเรียงตามหมวด (เหมือนแท็บ 1) · เส้นภายในเดินทางขวา · เส้นไปตาราง B เดินทางซ้าย
    แต่ละเส้นมีช่องทางเดินแนวตั้งของตัวเอง ไม่ทะลุกล่อง · ช่วงสั้นอยู่ใกล้กล่อง ช่วงยาวอยู่ไกล"""
    d = ov.Doc()
    pre = f"d{team}"
    d.nid = lambda p, _d=d: (setattr(_d, "n", _d.n + 1), f"{pre}-{p}-{_d.n}")[1]
    names_all = [n for _, ns in cats for n in ns]
    ins = [(s, tg) for s, tgs in internal.items() for tg in dict.fromkeys(tgs)
           if tg not in ov.SKIP_EDGE and tg in names_all and s in names_all]
    crs = [(s, tg) for s, tgs in cross.items() for tg in dict.fromkeys(tgs) if tg not in ov.SKIP_EDGE]
    rport, lport = {}, {}
    for s, tg in ins:
        rport[s] = rport.get(s, 0) + 1
        rport[tg] = rport.get(tg, 0) + 1
    for s, tg in crs:
        lport[s] = lport.get(s, 0) + 1
    hgt = {n: max(TH, 10 * max(rport.get(n, 0), lport.get(n, 0)) + 8) for n in names_all}

    btargets = sorted({tg for _, tg in crs}, key=lambda n: [x for _, ns in ov.B_CAT for x in ns].index(n))
    n_left = len(crs)
    LANE = 11
    xg = 0                                    # คอลัมน์กล่องเทา B
    xt = (TW + 20 + 40 + LANE * n_left + 40) if crs else 0   # คอลัมน์ตารางทีม
    title = d.box(xt, -100, 1100, 70, ov.title_html(team) + " · รายละเอียด FK ภายในทีม",
                  f"text;html=1;align=left;verticalAlign=top;fontSize=22;fontStyle=1;{GEN_MARK};")
    pos = {}
    y = 0
    warn = set(ov.C_CONFLICT) if team == "C" else (set(ov.B_CONFLICT) if team == "B" else set())
    for cname, names in cats:
        label = f"{cname}  ({len(names)} ตาราง)"
        hdr = 52 if len(label) > 30 else 34    # ชื่อหมวดยาวขึ้นสองบรรทัด
        h = hdr + sum(hgt[n] + GAP for n in names) + 6
        cid = d.box(xt, y, TW + 20, h, label, ov.cat_style(team))
        ty = hdr
        for n in names:
            pos[n] = (d.box(10, ty, TW, hgt[n], ("⚠️ " if n in warn else "") + n, ov.table_style(team, n in warn), parent=cid),
                      xt + 10, y + ty, TW, hgt[n])
            ty += hgt[n] + GAP
        y += h + 14
    H = y
    if btargets:
        bh = 34 + len(btargets) * (TH + 10 + GAP) + 6
        gy = max(0, (H - bh) / 2)
        gid = d.box(xg, gy, TW + 20, bh, "ตาราง B ที่อ้าง (ดูแท็บทีม B)",
                    "rounded=1;arcSize=3;whiteSpace=wrap;html=1;fillColor=#f3f4f6;strokeColor=#9ca3af;dashed=1;"
                    "verticalAlign=top;align=left;spacingLeft=10;spacingTop=4;fontSize=14;fontStyle=1;container=1;")
        for k, n in enumerate(btargets):
            cnt = sum(1 for _, tg in crs if tg == n)
            h = max(TH + 10, 10 * cnt + 8)
            pos["B:" + n] = (d.box(10, 34 + k * (TH + 10 + GAP), TW, TH + 10, n,
                                   "rounded=0;whiteSpace=wrap;html=1;fillColor=#f3f4f6;strokeColor=#9ca3af;fontColor=#4b5563;fontSize=13;",
                                   parent=gid), xg + 10, gy + 34 + k * (TH + 10 + GAP), TW, TH + 10)

    def ports(ends, side_pos):
        """ends {กล่อง: [(id เส้น, y ปลายอีกข้าง)]} → {(กล่อง, id เส้น): y}"""
        out = {}
        for box, lst in ends.items():
            lst.sort(key=lambda e: e[1])
            _, _, by, _, bh = side_pos[box]
            for k, (eid, _) in enumerate(lst):
                out[(box, eid)] = by + bh * (k + 1) / (len(lst) + 1)
        return out

    def cy(n):
        return pos[n][2] + pos[n][4] / 2

    # ขวา: เส้นภายใน
    ends = {}
    for k, (s, tg) in enumerate(ins):
        ends.setdefault(s, []).append((k, cy(tg) + (0.1 if s == tg else 0)))
        ends.setdefault(tg, []).append((k, cy(s) - (0.1 if s == tg else 0)))
    py = {}
    for box, lst in ends.items():
        lst.sort(key=lambda e: e[1])
        _, _, by, _, bh = pos[box]
        for j, (eid, _) in enumerate(lst):
            key = (box, eid)
            if key in py:                      # เส้นวนเข้าตัวเอง: ปลายที่สอง
                key = (box, eid, 2)
            py[key] = by + bh * (j + 1) / (len(lst) + 1)
    order = sorted(range(len(ins)), key=lambda k: abs(cy(ins[k][0]) - cy(ins[k][1])))
    xr = xt + 10 + TW
    lane_r = {}
    used = []                                  # [(lane index, y0, y1)] จัดช่องแบบ interval: ช่วงไม่ทับกันใช้ช่องเดียวกันได้
    for k in order:
        s, tg = ins[k]
        y0, y1 = sorted((cy(s), cy(tg)))
        li = 0
        while any(u[0] == li and not (y1 + 6 < u[1] or y0 - 6 > u[2]) for u in used):
            li += 1
        used.append((li, y0, y1))
        lane_r[k] = xr + 20 + 20 + LANE * li
    ne = 0
    for k, (s, tg) in enumerate(ins):
        sy = py[(s, k)]
        ty = py[(tg, k, 2)] if s == tg else py[(tg, k)]
        sid, _, sy0, _, sh = pos[s]
        tid, _, ty0, _, th = pos[tg]
        st = (f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=ERmandOne;startArrow=none;endSize=8;"
              f"strokeColor={ov.TEAM[team]['dark']};strokeWidth=1.5;"
              f"exitX=1;exitY={(sy - sy0) / sh:.4f};exitDx=0;exitDy=0;exitPerimeter=0;"
              f"entryX=1;entryY={(ty - ty0) / th:.4f};entryDx=0;entryDy=0;entryPerimeter=0;")
        d.edge(sid, tid, st, [(round(lane_r[k]), round(sy, 1)), (round(lane_r[k]), round(ty, 1))])
        ne += 1
    nlanes_r = (max(u[0] for u in used) + 1) if used else 0
    # ซ้าย: เส้นไปตาราง B
    nc = 0
    if crs:
        lend, tend = {}, {}
        for k, (s, tg) in enumerate(crs):
            lend.setdefault(s, []).append((k, pos["B:" + tg][2]))
            tend.setdefault("B:" + tg, []).append((k, cy(s)))
        sp = ports(lend, pos)
        tp = ports(tend, pos)
        # ช่องทางเดิน: ลงล่าง → ต้นทางบนกว่าได้ช่องใกล้ B · ขึ้นบน → ต้นทางล่างกว่าได้ช่องใกล้ B
        info = [(k, sp[(s, k)], tp[("B:" + tg, k)]) for k, (s, tg) in enumerate(crs)]
        down = sorted([e for e in info if e[1] <= e[2]], key=lambda e: -e[1])
        up = sorted([e for e in info if e[1] > e[2]], key=lambda e: e[1])
        seq = down + up                         # ใกล้คอลัมน์ทีม → ใกล้ B
        for j, (k, sy, ty) in enumerate(seq):
            s, tg = crs[k]
            lane = xt - 40 - LANE * j
            sid, _, sy0, _, sh = pos[s]
            tid, _, ty0, _, th = pos["B:" + tg]
            st = ("edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=ERmandOne;startArrow=none;endSize=8;"
                  "strokeColor=#9ca3af;strokeWidth=1.2;dashed=1;"
                  f"exitX=0;exitY={(sy - sy0) / sh:.4f};exitDx=0;exitDy=0;exitPerimeter=0;"
                  f"entryX=1;entryY={(ty - ty0) / th:.4f};entryDx=0;entryDy=0;entryPerimeter=0;")
            d.edge(sid, tid, st, [(round(lane), round(sy, 1)), (round(lane), round(ty, 1))])
            nc += 1
    W = xr + 60 + LANE * nlanes_r - xg
    legend = ("<b>อ่านแท็บนี้ยังไง</b><br>"
              f"• กรอบ = หมวด · กล่อง = ตาราง · เส้นสีทีมด้านขวา = FK ภายในทีม {team} ({ne} เส้น · หัวลูกศรชี้ตารางที่ถูกอ้าง)"
              + (f"<br>• เส้นเทาประด้านซ้าย = FK ไปตาราง B ({nc} เส้น · กล่องเทา)" if crs else "") + "<br>"
              + ("• ⚠️ กรอบแดงประ = ตารางที่ซ้ำกับอีกทีมและยังไม่ได้ตกลง (เส้นดำในแท็บภาพรวม)<br>" if warn else "") +
              "• ไม่วาดเส้นไป app_user (ผู้บันทึก/ผู้อนุมัติ · มีแทบทุกตาราง) · 1 เส้นต่อคู่ตาราง แม้มีหลายคอลัมน์<br>"
              "• " + legend_extra)
    d.box(xg, H + 30, max(W, 900), 120, legend,
          "text;html=1;whiteSpace=wrap;align=left;verticalAlign=top;fontSize=15;spacing=12;strokeColor=#999999;fillColor=#fafafa;rounded=1;")
    return d, ne, nc


def main():
    force = "--force" in sys.argv
    A, B, C = ov.load_a(), ov.load_b(), ov.load_c()
    b_names = {t["name"] for t in B}
    tabs = []
    ia = internal_a()
    cross_a = {t["name"]: [f["target"] for f in t["fks"]] for t in A}
    tabs.append(("A", ov.group_cats(A), ia, cross_a, "ที่มา: raw/erd/from-team-a/data-dict-academic.md"))
    ib = internal_b(b_names)
    tabs.append(("B", ov.B_CAT, ib, {}, "ที่มา: แท็บ v3 ของ erd-by-claude.drawio (ผังละเอียดมีคอลัมน์อยู่ที่นั่น)"))
    ic = {t["name"]: [f["target"] for f in t["internal"]] for t in C}
    cross_c = {t["name"]: [f["target"] for f in t["fks"]] for t in C}
    tabs.append(("C", ov.group_cats(C), ic, cross_c, "ที่มา: เล่มทีม C บท Database Design"))

    tree = ET.parse(ov.OUT)
    root = tree.getroot()
    existing = {dg.get("name"): dg for dg in root.findall("diagram")}
    for team, cats, internal, cross, extra in tabs:
        name = f"รายละเอียด ทีม {team}"
        old = existing.get(name)
        if old is not None and GEN_MARK not in ET.tostring(old, encoding="unicode") and not force:
            print("ข้าม", name, "(ถูกแก้มือแล้ว)")
            continue
        d, ne, nc = build_tab(team, cats, internal, cross, extra)
        xml = (f'<diagram id="ov-detail-{team}" name="{name}"><mxGraphModel grid="1" gridSize="10" page="0" pageScale="1"><root>'
               '<mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(d.cells) + "</root></mxGraphModel></diagram>")
        new = ET.fromstring(xml)
        if old is not None:
            idx = list(root).index(old)
            root.remove(old)
            root.insert(idx, new)
        else:
            root.append(new)
        print(name, "| ตาราง", sum(len(n) for _, n in cats), "| เส้นภายใน", ne, "| เส้นไป B", nc)
    root.set("pages", str(len(root.findall("diagram"))))
    ET.indent(tree, space="    ")
    tree.write(ov.OUT, encoding="utf-8", xml_declaration=False)


if __name__ == "__main__":
    sys.exit(main())
