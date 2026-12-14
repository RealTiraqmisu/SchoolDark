# SchoolDark — log

> ต่อท้ายอย่างเดียว · รูปแบบ `## [YYYY-MM-DD] <migrate|ingest|update|lint> | <เรื่อง> | <ไฟล์>`

## [2026-12-13] migrate | จัด materials เป็น wiki/raw + doc แบ่งตามเรื่อง | plan 363 ฝั่งเลขา
- ย้าย 56 ไฟล์ใน doc/ ตามเรื่อง (erd · usecase · swimlane · ai-workflow · system-architecture · present-proj1) · ต้นฉบับที่รากโฟลเดอร์เรื่อง · ฉบับลูกใน ver-doc/ ver-present/
- ai-bro: CONTEXT + adr → wiki/ · final-report + images · เล่มทีม A/C · handoff · present-proj1 · template → raw/ · ucpart*.py → tools/usecase-docx/
- ไฟล์รอลบ 5 ตัวอยู่ (delete this)/ ที่ราก repo
- ไม่เปลี่ยนชื่อไฟล์ · ไม่แตะเนื้อ/แท็บ drawio · แก้ path ใน AGENTS · TODO · CONTEXT · 3.5.3 · สคริปต์ tools/

## [2026-12-13] update | แตก present-proj1 เป็น school-org + user-journey | plan 364 ฝั่งเลขา
- `doc/present-proj1/` → `doc/school-org/` (ผังฝ่ายงาน) · `doc/user-journey/` (student-journey · user-journey-old-vs-new · archive ตัวอย่างสไตล์)
- แก้ path ใน AGENTS · TODO · index · present-256 7 ไฟล์ · กำกับ final-report ว่าเป็นเล่ม proj1 ทีม B

## [2026-12-13] ingest | data dictionary ฉบับ snake_case + ฉบับ ER v3 | plan 366 ฝั่งเลขา
- `doc/erd/spec/data-dict-proj1-snake.md` — 56 ตารางจากเล่ม 3.4.6 · เปลี่ยนแค่ชื่อตาราง/คอลัมน์ตามผัง v3 · Key Type Description ตรงเล่มทุกช่อง
- `doc/erd/spec/data-dict-v3.md` — 63 ตาราง 527 คอลัมน์จากแท็บ v3 · จุดชนข้ามทีมจากป้ายดำ + สีหัว + สีแถว · Type ยืมจากเล่ม
- สคริปต์ `ai-bro/tools/erd_v3_datadict.py` · ไม่แตะ drawio / final-report
