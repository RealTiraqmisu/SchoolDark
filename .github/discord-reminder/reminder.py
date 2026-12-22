"""เตือนงาน school dark ใน Discord ทุกวัน

อ่านงานจาก Notion database "School Dark's Deliverables"
แล้วส่งสรุปเข้า Discord ผ่าน webhook ตามค่าตั้งข้างล่าง
(ถ้าใส่ NOTION_SETTINGS_DB ไว้ จะอ่านค่าตั้งจาก Notion database "Discord Reminder Settings" มาทับแทน)

ค่าลับทั้งหมดมาจาก environment variable ห้ามเขียนลงไฟล์นี้
"""

# ===== ค่าตั้ง: แก้ตรงนี้ได้เลย แล้ว commit + push =====
NOTIFY_HOUR = 8          # ส่งได้ตั้งแต่กี่โมง เวลาไทย 0–23 (8 = ตั้งแต่ 8 โมงเช้า) ส่งรอบแรกที่ GitHub ปลุกหลังเวลานี้ วันละครั้ง
START_DAYS = [1]         # เตือนก่อนวันเริ่มงานกี่วัน (เริ่มวันนี้ เตือนเสมอ)
DUE_DAYS = [1, 7]        # เตือนก่อนวันส่งกี่วัน (ส่งวันนี้ กับ เลยกำหนด เตือนเสมอ)
SEND_WHEN_EMPTY = False  # True = วันที่ไม่มีงานก็ส่ง "วันนี้ไม่มีงาน"
SHOW_ONGOING = True      # True = วันที่มีข้อความส่ง จะแนบกลุ่ม ⏳ งานที่อยู่ระหว่างวันเริ่มกับวันส่งมาด้วย (⏳ ไม่ทำให้ส่งเอง)
# =======================================================

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

# เวลาไทย = UTC+7 ตลอดปี (ไทยไม่มีปรับเวลาฤดูร้อน) จึงไม่ต้องพึ่งฐานข้อมูล timezone
BKK = timezone(timedelta(hours=7))
NOTION_VERSION = "2026-12-01"
DONE_STATUSES = ["Done", "ช่างแม่งทุกคน"]
DISCORD_LIMIT = 2000
THAI_DAYS = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
# ชื่อคอลัมน์ที่สคริปต์ใช้ (Notion รุ่นใหม่ส่งมาแค่คอลัมน์ที่ขอ)
DELIVERABLE_COLUMNS = ["Name", "Deadline", "Team"]
SETTING_COLUMNS = ["Name", "เวลาแจ้ง", "เตือนก่อนเริ่ม", "เตือนก่อนส่ง", "เปิดใช้", "ส่งแม้ไม่มีงาน", "แสดงงานที่กำลังทำ"]


# ---------- 1. อ่านค่าตั้งต้น ----------

def load_env_file(path):
    """อ่านไฟล์ KEY=VALUE แล้วใส่ลง os.environ (ใช้ตอนทดสอบในเครื่องเท่านั้น)"""
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip().strip('"').strip("'")


def need(name):
    value = os.environ.get(name, "").strip()
    if not value:
        sys.exit(f"ไม่มีค่า {name} — ตั้งใน GitHub Secrets/Variables หรือในไฟล์ env")
    return value


# ---------- 2. คุยกับ Notion และ Discord ----------

def http_request(method, url, body, headers):
    data = None if body is None else json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    for key, value in headers.items():
        req.add_header(key, value)
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            text = res.read().decode("utf-8")
            return json.loads(text) if text else {}
    except urllib.error.HTTPError as e:
        host = url.split("/")[2]
        sys.exit(f"เรียก {host} ไม่ผ่าน: HTTP {e.code} {e.read().decode('utf-8', 'replace')[:300]}")


def notion_rows(database_id, token, wanted_columns, body=None):
    """ดึงทุกแถวของ database พร้อมคอลัมน์ที่ต้องการ

    Notion รุ่นใหม่แยก "database" (กล่อง) กับ "data source" (ตารางข้างใน) ออกจากกัน
    1) ถาม database ว่าตารางข้างในมี id อะไร
    2) ถามตารางว่ามีคอลัมน์อะไรบ้าง แล้วขอเฉพาะคอลัมน์ที่มีจริง (ขอชื่อที่ไม่มี Notion จะตอบ error)
    3) query ตาราง Notion ส่งมาทีละไม่เกิน 100 แถว จึงต้องวนขอต่อจนหมด
    """
    api = "https://api.notion.com/v1"
    headers = {"Authorization": f"Bearer {token}", "Notion-Version": NOTION_VERSION}
    database = http_request("GET", f"{api}/databases/{database_id}", None, headers)
    source_id = database["data_sources"][0]["id"]
    schema = http_request("GET", f"{api}/data_sources/{source_id}", None, headers)["properties"]
    columns = [c for c in wanted_columns if c in schema]
    query = urllib.parse.urlencode([("filter_properties", c) for c in columns])
    url = f"{api}/data_sources/{source_id}/query?{query}"
    body = dict(body or {})
    rows = []
    while True:
        page = http_request("POST", url, body, headers)
        rows.extend(page.get("results", []))
        if not page.get("has_more"):
            return rows
        body["start_cursor"] = page["next_cursor"]


# ---------- 3. แกะค่าจากแถวของ Notion ----------

def prop_text(prop):
    if not prop:
        return ""
    kind = prop.get("type")
    if kind in ("title", "rich_text"):
        return "".join(part.get("plain_text", "") for part in prop.get(kind, []))
    if kind == "number":
        return "" if prop.get("number") is None else str(prop["number"])
    if kind == "select":
        return (prop.get("select") or {}).get("name", "")
    if kind == "multi_select":
        return ", ".join(o["name"] for o in prop.get("multi_select", []))
    if kind == "people":
        return ", ".join(p.get("name", "") for p in prop.get("people", []) if p.get("name"))
    return ""


def parse_days(text, default):
    """ข้อความ "7, 1" → [7, 1] (ไม่สนช่องว่าง ข้ามตัวที่ไม่ใช่ตัวเลข) ถ้าว่างใช้ค่าเริ่มต้น"""
    days = {int(d) for d in text.replace(" ", "").split(",") if d.isdigit()}
    return sorted(days) if days else default


def read_settings(rows):
    """แถวแรกของ Discord Reminder Settings → dict ค่าตั้ง (ช่องไหนว่างหรือไม่มี database ใช้ค่าตั้งหัวไฟล์)"""
    settings = {"hour": NOTIFY_HOUR, "start_days": START_DAYS, "due_days": DUE_DAYS,
                "enabled": True, "send_empty": SEND_WHEN_EMPTY, "show_ongoing": SHOW_ONGOING}
    if not rows:
        return settings
    props = rows[0]["properties"]
    hour = (props.get("เวลาแจ้ง") or {}).get("number")
    if hour is not None:
        settings["hour"] = int(hour)
    settings["start_days"] = parse_days(prop_text(props.get("เตือนก่อนเริ่ม")), settings["start_days"])
    settings["due_days"] = parse_days(prop_text(props.get("เตือนก่อนส่ง")), settings["due_days"])
    if "เปิดใช้" in props:
        settings["enabled"] = bool(props["เปิดใช้"].get("checkbox"))
    if "ส่งแม้ไม่มีงาน" in props:
        settings["send_empty"] = bool(props["ส่งแม้ไม่มีงาน"].get("checkbox"))
    if "แสดงงานที่กำลังทำ" in props:
        settings["show_ongoing"] = bool(props["แสดงงานที่กำลังทำ"].get("checkbox"))
    return settings


def to_thai_date(text):
    """ข้อความวันที่ของ Notion → วันที่ตามเวลาไทย (ถ้ามีเวลาติดมาด้วย แปลงเป็นเวลาไทยก่อน)"""
    if "T" not in text:
        return date.fromisoformat(text)
    return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(BKK).date()


def dates_of(row):
    """คืน (วันเริ่ม, วันส่ง) ของแถวนี้

    ช่อง Deadline เป็นช่วงวัน → วันเริ่ม = start, วันส่ง = end
    ช่อง Deadline เป็นวันเดียว → ไม่มีวันเริ่ม (None), วันส่ง = วันนั้น
    """
    value = (row["properties"].get("Deadline") or {}).get("date")
    if not value or not value.get("start"):
        return None, None
    start = to_thai_date(value["start"])
    end = to_thai_date(value["end"]) if value.get("end") else None
    if end is None or end == start:
        return None, start
    return start, end


# ---------- 4. แบ่งกลุ่มงาน ----------

def days_label(days, verb):
    if days == 1:
        return f"พรุ่งนี้{verb}"
    return f"อีก {days} วัน{verb}"


def make_task(row, start, end, today):
    return {
        "name": prop_text(row["properties"].get("Name")) or "(ไม่มีชื่อ)",
        "team": prop_text(row["properties"].get("Team")),
        "url": row.get("url", ""),
        "start": start,
        "end": end,
        "left": (end - today).days,
    }


def group_tasks(rows, today, start_days, due_days):
    """คืน (กลุ่มงานที่จะเริ่ม, กลุ่มงานที่ต้องส่ง) แต่ละอันเป็น list ของ (หัวกลุ่ม, [งาน])"""
    starting = {0: []} | {d: [] for d in start_days}
    overdue, due = [], {0: []} | {d: [] for d in due_days}
    for row in rows:
        start, end = dates_of(row)
        if end is None:
            continue
        task = make_task(row, start, end, today)
        if start is not None and (start - today).days in starting:
            starting[(start - today).days].append(task)
        if task["left"] < 0:
            overdue.append(task)
        elif task["left"] in due:
            due[task["left"]].append(task)

    start_groups = []
    for days in sorted(starting):
        if starting[days]:
            label = "🟢 **เริ่มวันนี้**" if days == 0 else f"🔵 **{days_label(days, 'เริ่ม')}**"
            start_groups.append((label, starting[days]))

    due_groups = []
    if overdue:
        due_groups.append(("🔴 **เลยกำหนดแล้ว**", sorted(overdue, key=lambda t: t["end"])))
    for days in sorted(due):
        if due[days]:
            label = "🟠 **ส่งวันนี้**" if days == 0 else f"🟡 **{days_label(days, 'ส่ง')}**"
            due_groups.append((label, due[days]))
    return start_groups, due_groups


def ongoing_tasks(rows, today, due_days):
    """งานแบบช่วงวันที่วันนี้อยู่ระหว่างวันเริ่มกับวันส่ง เรียงตามวันส่ง
    ไม่รวมวันเริ่ม (ขึ้นใน 🚀 แล้ว) และวันที่งานนั้นขึ้นในกลุ่ม 📌 อยู่แล้ว เลยวันส่งไปจะย้ายไป 🔴 เลยกำหนดเอง"""
    already_due = {0, *due_days}
    tasks = []
    for row in rows:
        start, end = dates_of(row)
        if start is None or end is None:
            continue
        task = make_task(row, start, end, today)
        if start < today and task["left"] > 0 and task["left"] not in already_due:
            tasks.append(task)
    return sorted(tasks, key=lambda t: t["end"])


# ---------- 5. เขียนข้อความ ----------

def thai_date(d):
    return f"{THAI_DAYS[d.weekday()]} {d.day}/{d.month}/{d.year}"


def short_date(d):
    return f"{d.day}/{d.month}"


def task_line(task):
    """งานหนึ่งชิ้น = หัวข้อบรรทัดแรก + บรรทัดย่อยเยื้องเข้าไป (ทีม · วันที่) คืนเป็นข้อความหลายบรรทัดก้อนเดียว
    split_messages นับทั้งก้อนเป็นหน่วยเดียว จึงไม่ตัดบรรทัดย่อยแยกจากชื่องาน"""
    name = f"[{task['name']}](<{task['url']}>)" if task["url"] else task["name"]
    when = f"{short_date(task['start'])}–{short_date(task['end'])}" if task["start"] else f"ส่ง {short_date(task['end'])}"
    late = f" (เลยมา {-task['left']} วัน)" if task["left"] < 0 else ""
    lines = [f"- {name}"]
    if task["team"]:
        lines.append(f"  - ทีมที่เกี่ยวข้อง: {task['team']}")
    lines.append(f"  - วันที่: {when}{late}{task.get('note', '')}")
    return "\n".join(lines)


def build_lines(start_groups, due_groups, today, ongoing=()):
    lines = [f"📅 **งาน School Dark** — วัน{thai_date(today)}"]
    if not start_groups and not due_groups and not ongoing:
        lines.append("วันนี้ไม่มีงานที่ต้องเตือน 🎉")
    ongoing_groups = [("", [dict(t, note=f" · เหลือ {t['left']} วัน") for t in ongoing])] if ongoing else []
    for header, groups in (("## 🚀 งานที่จะเริ่ม", start_groups),
                           ("## ⏳ กำลังทำอยู่", ongoing_groups),
                           ("## 📌 งานที่ต้องส่ง", due_groups)):
        if not groups:
            continue
        lines.append("")
        lines.append(header)
        for i, (title, tasks) in enumerate(groups):
            if i > 0:
                lines.append("")   # เว้นบรรทัดระหว่างกลุ่มย่อย เช่น 🔴 กับ 🟡
            if title:
                lines.append(title)
            lines.extend(task_line(t) for t in tasks)
    return lines


def split_messages(lines, limit=DISCORD_LIMIT):
    """Discord รับข้อความละไม่เกิน 2,000 ตัวอักษร ถ้ายาวกว่านั้นตัดเป็นหลายข้อความตามบรรทัด"""
    messages, current = [], ""
    for line in lines:
        line = line[: limit - 1]
        candidate = f"{current}\n{line}" if current else line
        if len(candidate) > limit:
            messages.append(current)
            current = line
        else:
            current = candidate
    if current:
        messages.append(current)
    return messages


def send_discord(webhook_url, text):
    http_request(
        "POST",
        webhook_url,
        {"content": text, "allowed_mentions": {"parse": []}},
        # Discord ปฏิเสธ User-Agent ค่าเริ่มต้นของ Python จึงต้องตั้งเอง
        {"User-Agent": "SchoolDarkReminder/1.0"},
    )


# ---------- 6. ลำดับการทำงานหลัก ----------

def main():
    parser = argparse.ArgumentParser(description="เตือนงาน School Dark ใน Discord")
    parser.add_argument("--env-file", help="ไฟล์ KEY=VALUE สำหรับทดสอบในเครื่อง")
    parser.add_argument("--force", action="store_true", help="ส่งเลยไม่ต้องรอถึงเวลาแจ้ง")
    parser.add_argument("--dry-run", action="store_true", help="พิมพ์ข้อความออกจอ ไม่ส่งเข้า Discord")
    parser.add_argument("--mark-file", help="ไฟล์ที่จะเขียนไว้เมื่อวันนี้ตัดสินใจเสร็จแล้ว (workflow ใช้จำว่าวันนี้ส่งแล้ว)")
    args = parser.parse_args()

    def mark_done():
        # ปุ่ม Run workflow (--force) ไม่นับ เพื่อไม่ให้รอบเช้าตามปกติของวันนั้นหายไป
        if args.mark_file and not args.force:
            with open(args.mark_file, "w", encoding="utf-8") as f:
                f.write(now.date().isoformat())

    if args.env_file:
        load_env_file(args.env_file)
    token = need("NOTION_TOKEN")
    now = datetime.now(BKK)

    settings_db = os.environ.get("NOTION_SETTINGS_DB", "").strip()
    settings = read_settings(notion_rows(settings_db, token, SETTING_COLUMNS) if settings_db else [])
    if not settings["enabled"]:
        print("ปิดการเตือนอยู่ (ช่อง เปิดใช้ ใน Notion ไม่ได้ติ๊ก)")
        return
    # GitHub ปลุกไม่ตรงทุกชั่วโมง (บางวันเว้น 4–6 ชั่วโมง) จึงส่งรอบแรกที่ถึงหรือเลยเวลาแจ้ง
    # ส่วน "วันนี้ส่งไปแล้ว" workflow เป็นคนจำ (ดู --mark-file) รอบหลังของวันเดียวกันจะไม่มาถึงตรงนี้
    if not args.force and now.hour < settings["hour"]:
        print(f"ตอนนี้ {now:%H:%M} ยังไม่ถึงเวลาแจ้ง ({settings['hour']}:00) จบเลย")
        return

    status_filter = [{"property": "Status", "status": {"does_not_equal": s}} for s in DONE_STATUSES]
    rows = notion_rows(
        need("NOTION_DELIVERABLES_DB"),
        token,
        DELIVERABLE_COLUMNS,
        {"filter": {"and": [{"property": "Deadline", "date": {"is_not_empty": True}}] + status_filter}},
    )
    start_groups, due_groups = group_tasks(rows, now.date(), settings["start_days"], settings["due_days"])
    count = sum(len(tasks) for _, tasks in start_groups + due_groups)   # ⏳ ไม่นับ: ไม่ใช่ตัวทำให้ส่ง

    if count == 0 and not settings["send_empty"]:
        print("ไม่มีงานเข้าเกณฑ์ และไม่ได้ติ๊ก ส่งแม้ไม่มีงาน จึงไม่ส่ง")
        mark_done()   # วันนี้ตัดสินแล้ว รอบหลังไม่ต้องดึง Notion ซ้ำ
        return

    # ถึงตรงนี้แปลว่าจะส่งแล้ว (มีงานเข้าเกณฑ์ หรือเปิด ส่งแม้ไม่มีงาน) จึงค่อยแนบ ⏳ ให้ดูพร้อมกัน
    ongoing = ongoing_tasks(rows, now.date(), settings["due_days"]) if settings["show_ongoing"] else []
    messages = split_messages(build_lines(start_groups, due_groups, now.date(), ongoing))
    if args.dry_run:
        print("\n\n----- ข้อความถัดไป -----\n\n".join(messages))
        return
    webhook = need("DISCORD_WEBHOOK_URL")
    for text in messages:
        send_discord(webhook, text)
    mark_done()
    # repo เป็น public ใครก็อ่าน log ได้ จึงพิมพ์แค่จำนวน ไม่พิมพ์ชื่องาน
    print(f"ส่งเข้า Discord แล้ว {count} รายการ ({len(messages)} ข้อความ)")


if __name__ == "__main__":
    main()
