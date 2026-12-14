# SchoolDark — แผนที่ไฟล์

> หน้านี้คือ: ป้ายบอกทางทุกโฟลเดอร์ใน `materials/` · กติกาอยู่ `AGENTS.md` ที่ราก repo · ประวัติการย้ายอยู่ [schooldark-log.md](schooldark-log.md)

## ai-bro/wiki/ — ความรู้ล่าสุด (AI แก้ทับได้ · จดใน log)

- [CONTEXT.md](CONTEXT.md) — คำศัพท์ของ ER ทีม B (คำไหนใช้ คำไหนห้ามใช้)
- [adr/0001-application-is-a-log.md](adr/0001-application-is-a-log.md) — การตัดสินใจเรื่อง ER: ใบสมัครเป็น log
- [adr/0002-no-person-table.md](adr/0002-no-person-table.md) — การตัดสินใจเรื่อง ER: ไม่มีตาราง person
- [schooldark-log.md](schooldark-log.md) — บันทึกการย้าย/เขียน/แก้ wiki (ต่อท้ายอย่างเดียว)

## ai-bro/raw/ — ของดิบ ห้ามแก้มือ

- [final-report.md](../raw/final-report.md) — **SSOT** เล่ม proj1 ทีม B (เล่มรายงาน/SRS) แปลงจาก Word (สคริปต์เขียนทับทั้งไฟล์) · รูปอยู่ `raw/images/` (84 รูป)
- `raw/word/` — ที่วาง .docx เล่มจริง (ตอนนี้ไม่มีเล่ม) · `template-real-layout-proj1-doc-for-ai.docx` เป็นต้นแบบ layout ไม่ใช่เล่ม ห้ามแปลง
- [team-books/team-a-final-proj1.md](../raw/team-books/team-a-final-proj1.md) — เล่ม proj1 ทีม A (รูปใน `team-a-final-proj1-images/`)
- [team-books/team-c-final-proj1.md](../raw/team-books/team-c-final-proj1.md) — เล่ม proj1 ทีม C (รูปใน `team-c-final-proj1-images/`)
- [team-books/team-a-cross-team-change-summary.md](../raw/team-books/team-a-cross-team-change-summary.md) — สรุปของที่ทีม A ขอเปลี่ยนข้ามทีม
- `raw/handoff/` — บันทึกส่งต่อจาก AI ตัวก่อน 7 ไฟล์ (2026-11-08 ถึง 2026-11-17) · handoff ใหม่เขียนที่นี่
- `raw/present-proj1/` — `script-proj1-from-care.md` (สคริปต์พูดร่างของแคลร์) · `2026-11-15-presentation-scope.md` (เอกสารคุมเนื้อสไลด์ proj1)

## ai-bro/tools/ — สคริปต์

- `convert_docx_to_md.py` — แปลง Word เป็น `raw/final-report.md` (คำสั่งอยู่ AGENTS.md)
- `convert_pdf_to_md.py` — แปลง PDF เป็น md
- `chen-slides/` — สร้างสไลด์ Chen จาก `doc/erd/ver-doc/erd-hierarchical-chen-a4.drawio`
- `present-256/` — สคริปต์ครั้งเดียวของสไลด์ proj1 (หยุดแก้แล้ว)
- `erd-merge/` — สคริปต์ตอน merge ER กับทีม A (plan 229–230 ฝั่งเลขา)
- `usecase-docx/` — สร้างตาราง use case description เป็น docx (`ucpart1–3` · `fill_one_tpl`)
- `erd_v3_datadict.py` — สร้าง data dictionary 2 ไฟล์ใน `doc/erd/spec/` จากแท็บ ER v3 + เล่ม proj1 (รันซ้ำทุกครั้งที่แก้ผัง)

## ai-bro/TODO.md — งานทั้งหมดของทีม

## doc/<เรื่อง>/ — diagram ของทีม (ต้นฉบับที่ราก · ver-doc = A4 · ver-present = 16:9)

- `erd/` — ต้นฉบับ `erd-by-claude.drawio` (แท็บ ER v3) · `ver-doc/` ER A4 · Chen A4 · `ver-present/` Chen สไลด์ · db-subject-areas · `spec/` erd-spec · erd-narrative · erd-types · data dict docx · `data-dict-v3.md` (ตรงผัง v3 + จุดชนทีม A/C · ใช้ภายใน) · `data-dict-registry-v3.md` (ฉบับส่งทีม A/C มีชนิดข้อมูลตามข้อตกลง + ข้อบังคับ) · `reply-to-team-a-2026-12-13.md` · `team-b-db-merge-decisions-2026-12-13.md` · แท็บ "พักไว้" = ตารางลา/บัตรสาย · `data-dict-proj1-snake.md` (เล่ม proj1 ชื่อ snake_case) · `archive/` ร่าง ER ยุคแรก · ไฟล์ Chen ที่ไม่ใช้ · old-data-dict
- `usecase/` — ต้นฉบับ `usecase-merge-all.drawio` (แท็บ `all`) · `ver-present/` usecase-package · `spec/` use case description md/docx · `archive/` ร่าง use case/sequence ยุคแรก · old-*
- `swimlane/` — ต้นฉบับ `swimlane.drawio` (แท็บหน้า A4 ยังอยู่ในไฟล์นี้) · `ver-present/` staff-teacher-swimlane · staff-record-flow
- `ai-workflow/` — ต้นฉบับ `unit3-how-we-work.drawio` · `3.5.3-ai-workflow.md` (ร่างเนื้อ 3.5.3 รอคอมเมนต์) · `ver-doc/` ai-workflow-a4
- `system-architecture/` — ต้นฉบับ `system-architecture.drawio`
- `school-org/` — `2026-11-11-thai-school-staff-structure.drawio` ผังฝ่ายงาน/บุคลากรโรงเรียน + สีทีม A/B/C (ใช้ในเล่มและสไลด์)
- `user-journey/` — `2026-11-15-student-journey.drawio` · `2026-11-15-user-journey-old-vs-new.drawio` เส้นทางผู้ใช้ ระบบเดิม vs ใหม่ (ใช้ในเล่มและสไลด์) · `archive/` ตัวอย่างสไตล์

## หน้าเรื่องที่จะเขียน (plan ถัดไป)

- merge DB กับทีม A/C
- ER v3 + สีทีม
- scope + use case
- พรีเซนต์ proj1 + test plan

*อัปเดตล่าสุด: 2026-12-13*
