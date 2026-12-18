# SchoolDark — แผนที่ไฟล์

> หน้านี้คือ: ป้ายบอกทางทุกไฟล์ใน `materials/` · กติกาอยู่ `AGENTS.md` ที่ราก repo · ประวัติการย้ายอยู่ [schooldark-log.md](../raw/_ai/schooldark-log.md)
> จัดใหม่ 2026-12-15 (plan 380 ฝั่งเลขา): `wiki/` = ไฟล์ที่คนเปิด · `raw/` = ไฟล์ที่คนไม่เปิด แบ่งตามเรื่อง · `tools/` = สคริปต์

## wiki/ — ไฟล์ที่คนเปิด

- [TODO.md](../../TODO.md) — งานทั้งหมดของทีม (ที่เดียว · อยู่ราก repo ข้าง AGENTS.md)
- `usecase-merge-all.drawio` — use case ต้นฉบับ (แท็บ `all`)
- `swimlane.drawio` — swimlane ต้นฉบับ (แท็บหน้า A4 ยังอยู่ในไฟล์นี้)
- `user-journey-student.drawio` · `user-journey-old-vs-new.drawio` — เส้นทางผู้ใช้ ระบบเดิม vs ใหม่ (ใช้ในเล่มและสไลด์)
- `school-org-staff-structure.drawio` — ผังฝ่ายงาน/บุคลากรโรงเรียน + สีทีม A/B/C (ใช้ในเล่มและสไลด์)
- `system-architecture.drawio` — สถาปัตยกรรมระบบ
- `ai-workflow-unit3-how-we-work.drawio` · [ai-workflow-3.5.3.md](ai-workflow-3.5.3.md) — ลำดับการทำงานร่วมกับ AI (ร่างเนื้อ 3.5.3 รอคอมเมนต์)

### wiki/books/ — เล่ม proj1 (แปลงจาก Word · ห้ามแก้มือ)

- [final-report.md](books/final-report.md) — **SSOT** เล่ม proj1 ทีม B (เล่มรายงาน/SRS) · รูปอยู่ `books/images/` (84 รูป)
- [team-a-final-proj1.md](books/team-a-final-proj1.md) — เล่ม proj1 ทีม A (รูปใน `team-a-final-proj1-images/`)
- [team-c-final-proj1.md](books/team-c-final-proj1.md) — เล่ม proj1 ทีม C (รูปใน `team-c-final-proj1-images/`)
- [team-a-cross-team-change-summary.md](books/team-a-cross-team-change-summary.md) — สรุปของที่ทีม A ขอเปลี่ยนข้ามทีม

### wiki/ — ผัง ER

- `erd-by-claude.drawio` — ต้นฉบับ ER (แท็บ v3 · แท็บ "พักไว้" = ตารางลา/บัตรสาย)
- `erd-overview-3-teams.drawio` — ER สามทีม (plan 381) · แท็บ "ภาพรวม" ทุกตาราง + เส้น FK ข้ามทีม + เส้นดำคู่ที่ยังชน (จัดเส้นมือแล้ว) · แท็บ "รายละเอียด ทีม A / B / C" เส้น FK ภายในทีม + FK ไปตาราง B

### wiki/erd/ — เอกสารประกอบ ER (เปิด [README.md](erd/README.md) ก่อน)

- `data-dict/` — data dictionary สามทีม (plan 381): [README.md](erd/data-dict/README.md) อ่านก่อน · [data-dict-team-b.md](erd/data-dict/data-dict-team-b.md) ตารางเราครบ · [data-dict-team-a.md](erd/data-dict/data-dict-team-a.md) · [data-dict-team-c.md](erd/data-dict/data-dict-team-c.md) ฉบับเต็ม · [data-dict-team-a-short.md](erd/data-dict/data-dict-team-a-short.md) · [data-dict-team-c-short.md](erd/data-dict/data-dict-team-c-short.md) ฉบับย่อ (FK ที่ชี้มาหาเรา + คู่ที่ยังชน) · สคริปต์สร้าง ห้ามแก้มือ
- `to-other-teams/` — ของที่ส่งทีมอื่น: [reply-to-team-a-2026-12-13.md](erd/to-other-teams/reply-to-team-a-2026-12-13.md) คำตอบทีม A · [reply-to-team-c-2026-12-16.md](erd/to-other-teams/reply-to-team-c-2026-12-16.md) ข้อตกลงและคำถามถึงทีม C เรื่องรวม DB (ไล่ถามทีละข้อ)

#### wiki/erd/decisions/ — ผลตัดสินที่ผ่าน grill (grill รอบใหม่เขียนที่นี่)

- [team-b-db-merge-decisions-2026-12-13.md](erd/decisions/team-b-db-merge-decisions-2026-12-13.md) — ผลตัดสินรวม DB กับทีม A
- [team-b-team-c-decisions-2026-12-18.md](erd/decisions/team-b-team-c-decisions-2026-12-18.md) — ผลตัดสินรวม DB กับทีม C + รายการแก้ผังให้แชท ER
- [erd-spec.md](erd/decisions/erd-spec.md) — ผล grill ER ตั้งแต่ พ.ย. + ❓ ที่ยังไม่ตัดสิน
- [adr/0001-application-is-a-log.md](erd/decisions/adr/0001-application-is-a-log.md) — ใบสมัครเป็น log · [adr/0002-no-person-table.md](erd/decisions/adr/0002-no-person-table.md) — ไม่มีตาราง person

## raw/ — ไฟล์ที่คนไม่เปิด (ห้ามแก้เนื้อ · เพิ่มไฟล์ได้)

- `_ai/` — ของ AI (**ข้อยกเว้น: AI อัปเดตได้**): [schooldark-log.md](../raw/_ai/schooldark-log.md) (ต่อท้ายอย่างเดียว) · [CONTEXT.md](../raw/_ai/CONTEXT.md) คำศัพท์ ER ทีม B · `handoff/` 7 ไฟล์ (8–17 พ.ย. · path ข้างในเป็นของเก่า) · handoff ใหม่เขียนที่นี่
- `books/word/` — ที่วาง .docx เล่มจริง (ตอนนี้ไม่มีเล่ม) · `template-real-layout-proj1-doc-for-ai.docx` เป็นต้นแบบ layout ห้ามแปลง
- `erd/` — `from-team-a/` · `from-team-c/` = ที่วางไฟล์ที่ทีมนั้นส่งมา (`for-registry-team.md` · `learning-area-teacher-learning-area.md` · `data-dict-academic.md` ของทีม A · `data-dic-teamC.md` ของทีม C 15 ธ.ค.) · `ver-doc/` ER A4 · Chen A4 · `ver-present/` Chen สไลด์ · db-subject-areas · `archive/` ร่าง ER ยุคแรก · erd-narrative · erd-types · erd-by-claude.md + guide · docx ของ opencode · สำรองก่อน plan 370/377/378
- `usecase/` — `ver-present/` usecase-package · `spec/` use case description md/docx · `archive/` ร่าง use case/sequence ยุคแรก
- `swimlane/` — `ver-present/` staff-teacher-swimlane · staff-record-flow
- `user-journey/` — `archive/` ตัวอย่างสไตล์
- `ai-workflow/` — `ver-doc/` ai-workflow-a4
- `system-architecture/` — `system-architecture2.png`
- `present-proj1/` — `script-proj1-from-care.md` (สคริปต์พูดร่างของแคลร์) · `2026-11-15-presentation-scope.md` (เอกสารคุมเนื้อสไลด์ proj1)

## tools/ — สคริปต์

- `convert_docx_to_md.py` — แปลง Word เป็น `wiki/books/final-report.md` (คำสั่งอยู่ AGENTS.md)
- `convert_pdf_to_md.py` — แปลง PDF เป็น md
- `chen-slides/` — สร้างสไลด์ Chen จาก `raw/erd/ver-doc/erd-hierarchical-chen-a4.drawio`
- `present-256/` — สคริปต์ครั้งเดียวของสไลด์ proj1 (หยุดแก้แล้ว · path ข้างในบางไฟล์เป็นของเก่า)
- `erd-merge/` — สคริปต์ตอน merge ER กับทีม A (plan 229–230 ฝั่งเลขา)
- `usecase-docx/` — สร้างตาราง use case description เป็น docx (`ucpart1–3` · `fill_one_tpl`)
- `erd_v3_registry_dict.py` — สร้าง `wiki/erd/data-dict/data-dict-team-b.md` จากแท็บ ER v3 (รันทุกครั้งที่แก้ผัง) · `erd_v3_datadict.py` — ไฟล์ฟังก์ชันอ่านผังที่สคริปต์อื่นยืม (ผลของตัวเองเขียนลง `raw/erd/archive/` · เลิกใช้แล้ว)
- `erd-overview/` — `build_overview.py` สร้างผังภาพรวมสามทีม (หยุดเองถ้าผังถูกแก้มือ) · `build_team_dicts.py` สร้าง data dict ทีม A / C ทั้งฉบับเต็มและฉบับย่อ · `build_detail_tabs.py` สร้างแท็บรายละเอียด 3 แท็บ (ไม่แตะแท็บภาพรวม · ข้ามแท็บที่ถูกแก้มือ)

## หน้าเรื่องที่จะเขียน (plan ถัดไป)

- merge DB กับทีม A/C
- ER v3 + สีทีม
- scope + use case
- พรีเซนต์ proj1 + test plan

*อัปเดตล่าสุด: 2026-12-15*
