# AGENTS.md — อ่านก่อนทำงานใน repo นี้

ไฟล์นี้สำหรับ AI ทุกตัว (Claude · opencode · Copilot · ตัวอื่น ๆ) ที่เข้ามาทำงานใน SchoolDark

## อ่านตามลำดับนี้ก่อนเริ่มงาน

0. `materials/ai-bro/wiki/schooldark-index.md` — **แผนที่ทุกไฟล์ใน `materials/`** สรุปไฟล์ละ 1 บรรทัด
1. `materials/ai-bro/raw/final-report.md` (เล่ม proj1 ทีม B) — **ต้นฉบับที่เดียว (SSOT)** ของเล่มรายงาน/SRS: requirement · use case · ER · data dictionary · สถาปัตยกรรม · ไฟล์ยาว ให้ค้นหัวข้อก่อน ไม่ต้องอ่านทั้งไฟล์
2. `materials/ai-bro/wiki/CONTEXT.md` — คำศัพท์ของ ER ทีม B (คำไหนใช้ คำไหนห้ามใช้)
3. `materials/ai-bro/TODO.md` — **งานทั้งหมดของทีมอยู่ที่นี่ที่เดียว** มีกติกาอยู่หัวไฟล์
4. `materials/ai-bro/raw/handoff/` — บันทึกส่งต่อจาก AI ตัวก่อน (อ่านไฟล์ล่าสุด)

## แผนที่ `materials/ai-bro/` (ของ AI ทุกตัว · 3 ชั้น)

| โฟลเดอร์ | มีอะไร | แก้ได้ไหม |
|---|---|---|
| `wiki/` | ความรู้ฉบับล่าสุด: `schooldark-index.md` (แผนที่) · `schooldark-log.md` (ต่อท้ายอย่างเดียว) · `CONTEXT.md` · `adr/` (การตัดสินใจเรื่อง ER) | AI แก้ทับให้เป็นปัจจุบันได้ · จดใน log ทุกครั้ง |
| `raw/` | ของดิบ: `final-report.md` + `images/` (แปลงจาก Word) · `word/` (ที่วาง .docx เล่มจริง + template) · `team-books/` (เล่มทีม A/C) · `handoff/` · `present-proj1/` (สคริปต์แคร์ · presentation-scope) | **ห้ามแก้มือ** · เพิ่มไฟล์ใหม่ได้ (handoff ใหม่ · Word ฉบับใหม่) |
| `tools/` | สคริปต์ (แปลง Word · chen-slides · present-256 · erd-merge · usecase-docx · erd_v3_datadict) | ได้ |
| `TODO.md` | งานทั้งหมดของทีม | ได้ ตามกติกาหัวไฟล์ |

## แผนที่ `materials/doc/` (ที่เดียว · ย้ายไฟล์เมื่อไหร่ แก้ตรงนี้)

แบ่ง **ตามเรื่อง** · ต้นฉบับ (ver-full) วางที่รากโฟลเดอร์เรื่อง · ฉบับลูกอยู่โฟลเดอร์ย่อย

| โฟลเดอร์ | ต้นฉบับ (ราก) | โฟลเดอร์ย่อย |
|---|---|---|
| `erd/` | `erd-by-claude.drawio` แท็บ "ER ทั้งระบบ (ต้นฉบับ · แก้ที่นี่ที่เดียว) v3" + แท็บ draft | `ver-doc/` ER A4 · Chen A4 · `ver-present/` Chen สไลด์ · db-subject-areas · `spec/` erd-spec · data dict (`data-dict-v3.md` = ฉบับตรงผัง v3 + จุดชนทีม A/C · `data-dict-proj1-snake.md` = ฉบับเล่ม proj1 ชื่อ snake_case · สร้างด้วย `ai-bro/tools/erd_v3_datadict.py` ห้ามแก้มือ) · `archive/` |
| `usecase/` | `usecase-merge-all.drawio` (แท็บ `all` = ต้นฉบับ) | `ver-present/` usecase-package · `spec/` use case description · `archive/` (รวม sequence-noeysod) |
| `swimlane/` | `swimlane.drawio` | `ver-present/` staff-teacher-swimlane · staff-record-flow |
| `ai-workflow/` | `unit3-how-we-work.drawio` · `3.5.3-ai-workflow.md` (ร่างเนื้อ 3.5.3 รอเนยสดคอมเมนต์ `(( ))` · plan 245) | `ver-doc/` ai-workflow-a4 (รูป 3.5.3) |
| `system-architecture/` | `system-architecture.drawio` | — |
| `school-org/` | `2026-11-11-thai-school-staff-structure.drawio` (ผังฝ่ายงาน/บุคลากรโรงเรียน + สีทีม A/B/C · ใช้ในเล่มและสไลด์) | — |
| `user-journey/` | `2026-11-15-student-journey.drawio` · `2026-11-15-user-journey-old-vs-new.drawio` (เส้นทางผู้ใช้ ระบบเดิม vs ใหม่ · ใช้ในเล่มและสไลด์) | `archive/` ตัวอย่างสไตล์ |

กติกาโฟลเดอร์:
1. `ver-doc/` = A4 ลงเล่ม · `ver-present/` = 16:9 สไลด์ · `spec/` = เอกสารประกอบที่ไม่ใช่ diagram · `archive/` = เลิกใช้ อ่านอย่างเดียว
2. สร้างโฟลเดอร์ย่อยเมื่อมีไฟล์เท่านั้น · เรื่องใหม่ = โฟลเดอร์เรื่องใหม่
3. ทำต้นฉบับให้เสร็จก่อน แล้วค่อยแตกเป็น ver-doc / ver-present
4. 1 ไฟล์ = ปลายทางเดียว (ต้นฉบับ / A4 / 16:9) · แท็บ = หน้าย่อยของปลายทางนั้น

- แท็บใน `erd/ver-doc/` มีที่เดียว (เอาออกจากไฟล์หลักแล้ว) · **ถ้าแก้ ER ทั้งระบบใน `erd/erd-by-claude.drawio` ต้องแก้แท็บลงเล่มใน `erd/ver-doc/` ตามเอง** ไม่มีอะไร sync ให้
- copy แท็บระหว่างไฟล์: คัดก้อน `<diagram>` ทั้งก้อนตรงตัว ห้ามแก้ไฟล์ต้นทาง

## สีประจำทีม (ใช้ทุก diagram · สไลด์ · รายงาน)

ตกลง 2026-12-13 · ใช้ชุดนี้ทุกครั้งที่ต้องแยกว่าของชิ้นไหนเป็นของทีมไหน

| ทีม | ระบบ | สี | hex |
|---|---|---|---|
| A | บริหารจัดการงานวิชาการ | ฟ้าเขียว | `#2DD4BF` |
| B (ทีมเรา) | ข้อมูลหลัก งานทะเบียน รับสมัคร + IAM | แดง | `#F87171` |
| C | Student Care Track (ดูแลช่วยเหลือนักเรียน) | เหลือง | `#FACC15` |

ใน ER ทั้งระบบ (`materials/doc/erd/erd-by-claude.drawio` แท็บ v3) ใช้สีนี้แบบนี้:
- หัวตารางดำ `#1a1a1a` แปลว่าเกี่ยวกับการ merge ข้ามทีม · **สีชื่อตาราง** บอกว่าเป็นของทีมไหน (แดง = ตารางของเราที่ merge แล้ว · ฟ้าเขียว = ตารางของ A ที่เราเอามาใช้ · เหลือง = ของ C) · **ชื่อขาว** = ชนกันแน่แต่ยังไม่ได้ตกลง
- แถวคอลัมน์ที่ระบายพื้นสีทีม (ตัวหนังสือดำ) = คอลัมน์ที่เพิ่ม/เปลี่ยนเพราะทีมนั้นขอ
- ป้ายดำเหนือ/ใต้ตาราง บอกว่า merge มาจากตารางไหน หรือชนกับทีมไหน
- กล่อง "(เดิม)" พื้นส้มอ่อน ตัวเทา กรอบประ + เส้นประเทา = หน้าตาตารางของเราก่อน merge

## กติกา

- `materials/ai-bro/` คือโฟลเดอร์กลางของ AI ทุกตัว ไม่ใช่ของเครื่องมือตัวไหน · ของที่เกี่ยวกับ AI (handoff · tools · TODO) อยู่ที่นี่ ไม่เก็บไว้แค่ใน `.claude/` `.opencode/` หรือโฟลเดอร์ชั่วคราว
- `materials/doc/` คือไฟล์ทำงานของทีม (drawio · ER · use case) ที่ใช้ปรับเล่ม
- **เล่มแก้ใน Word เท่านั้น** ห้ามแก้ `final-report.md` ตรง ๆ (สคริปต์เขียนทับทั้งไฟล์)
- แปลง Word → md: `materials/ai-bro/raw/word/` มีแต่เอกสารเล่มโครงงานเท่านั้น · เรียง `.docx` ตามเวลาแก้ล่าสุด เลือกไฟล์ใหม่สุด (ข้าม `~$*.docx` และ template) · ถ้าไม่มี .docx เล่ม ห้ามแปลง · `materials/ai-bro/raw/word/template-real-layout-proj1-doc-for-ai.docx` เป็นแค่ต้นแบบ layout/heading ไม่ใช่เล่ม ห้ามแปลง · บอกเจ้าของก่อนว่าจะแปลงไฟล์ไหน แล้วรัน
  `python materials/ai-bro/tools/convert_docx_to_md.py "materials/ai-bro/raw/word/<newest>.docx" materials/ai-bro/raw/final-report.md materials/ai-bro/raw/images`
- งานใหม่ / งานค้าง → `TODO.md` · handoff เขียนแค่ "ทำอะไรไป รู้อะไรมา" ไม่เก็บ todo · ชื่อ handoff `raw/handoff/YYYY-MM-DD-topic.md`
- ย้าย/เพิ่มไฟล์ใน `materials/` → แก้แผนที่ในไฟล์นี้ + `wiki/schooldark-index.md` แล้วต่อท้าย `wiki/schooldark-log.md`
- ไฟล์รอลบอยู่ `(delete this)/` ที่ราก repo (อยู่ใน `.gitignore` ไม่ขึ้น git)
- ห้าม commit / push ถ้าเจ้าของไม่สั่ง · ห้ามลบไฟล์ของคนอื่น
- คุยกับเจ้าของเป็นภาษาไทย ตรง ๆ สั้น ๆ · ก่อนตัดสินเรื่องใหญ่ ถามหนึ่งคำถามพร้อมตัวเลือกที่แนะนำ
