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
