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

## [2026-12-15] update | จัด doc/erd: ของเก่าเข้า archive + README บอกทางอ่าน | plan 379 ฝั่งเลขา

- ย้าย `spec/` → `erd/archive/` 7 ไฟล์: erd-by-claude.md · erd-by-claude-guide.md · erd-types.md · erd-narrative.md · data dict/คำอธิบาย ER .docx ของ opencode 3 ไฟล์ (เนยสดไม่เคยใช้ · ทำก่อน v3)
- ใหม่ `doc/erd/README.md`: ลำดับอ่าน · ไฟล์ไหนแก้มือได้ ไฟล์ไหนสคริปต์สร้าง · ทำไมของใน archive เลิกใช้
- `spec/` เหลือ 7 ไฟล์ที่ใช้อยู่ · `ver-doc/` `ver-present/` ไม่แตะ · `erd-by-claude.drawio` ไม่แตะ

## [2026-12-15] update | จัด materials ใหม่: wiki = คนเปิด · raw = คนไม่เปิด | plan 380 ฝั่งเลขา

- เลิกชั้น `ai-bro/` กับ `doc/` (โฟลเดอร์ว่างอยู่ `(delete this)/empty-dirs-plan380/`) · ชั้นบนเหลือ `wiki/` `raw/` `tools/`
- `wiki/`: index · TODO · ผังต้นฉบับ (เรื่องไฟล์น้อยใช้ชื่อ `<เรื่อง>-<ชื่อ>` ตัดวันที่ออก: `user-journey-student` · `user-journey-old-vs-new` · `school-org-staff-structure` · `ai-workflow-unit3-how-we-work` · `ai-workflow-3.5.3.md`) · `books/` (final-report + เล่ม A/C) · `erd/` (ต้นฉบับ + spec ที่ใช้อยู่)
- `raw/`: `_ai/` (log นี้ · CONTEXT · adr · handoff) · `books/word/` · `erd/` (`from-team-a/` รวม data-dict-academic · ver-doc · ver-present · archive) · `usecase/` · `swimlane/` · `user-journey/` · `ai-workflow/` · `system-architecture/` · `present-proj1/`
- แก้ path: AGENTS.md (แผนที่ใหม่) · index เขียนใหม่ · `wiki/erd/README.md` · สคริปต์ใน tools (erd_v3_datadict ROOT = parents[2]) · `.claude/index-check.json` (+ `strict: materials/wiki`) · hook เงียบ
- (ต่อ · grill รอบ 3) `erd-by-claude.drawio` → `wiki/` · `wiki/erd/to-other-teams/` (reply-to-team-a · data-dict-registry-v3 · data-dict-v3) · ใหม่ `wiki/decisions/` (merge-decisions · erd-spec · adr จาก raw/_ai) · `data-dict-proj1-snake.md` → `raw/erd/` · `TODO.md` → ราก repo
- (ต่อ · เนยสดจัดมือ) `decisions/` → `wiki/erd/decisions/` · `data-dict-v3.md` → `wiki/erd/` · แก้ path ตามทุกไฟล์
