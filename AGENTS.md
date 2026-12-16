# AGENTS.md — อ่านก่อนทำงานใน repo นี้

ไฟล์นี้สำหรับ AI ทุกตัว (Claude · opencode · Copilot · ตัวอื่น ๆ) ที่เข้ามาทำงานใน SchoolDark

## อ่านตามลำดับนี้ก่อนเริ่มงาน

0. `materials/wiki/schooldark-index.md` — **แผนที่ทุกไฟล์ใน `materials/`** สรุปไฟล์ละ 1 บรรทัด
1. `materials/wiki/books/final-report.md` (เล่ม proj1 ทีม B) — **ต้นฉบับที่เดียว (SSOT)** ของเล่มรายงาน/SRS: requirement · use case · ER · data dictionary · สถาปัตยกรรม · ไฟล์ยาว ให้ค้นหัวข้อก่อน ไม่ต้องอ่านทั้งไฟล์
2. `materials/raw/_ai/CONTEXT.md` — คำศัพท์ของ ER ทีม B (คำไหนใช้ คำไหนห้ามใช้)
3. `TODO.md` (ราก repo ข้างไฟล์นี้) — **งานทั้งหมดของทีมอยู่ที่นี่ที่เดียว** มีกติกาอยู่หัวไฟล์
4. `materials/raw/_ai/handoff/` — บันทึกส่งต่อจาก AI ตัวก่อน · **path ข้างในเป็นของก่อนจัดโครง (plan 363 · 380) ห้ามเชื่อ path ใช้แผนที่ข้างล่างแทน**

## แผนที่ `materials/` (3 ชั้น · จัดใหม่ 2026-12-15 plan 380 ฝั่งเลขา)

แบ่งตาม **คนเปิดหรือไม่เปิด**: เจ้าของเปิดไม่กี่ไฟล์ ไฟล์พวกนั้นอยู่ `wiki/` · ที่เหลือที่ AI ต้องหาเจออยู่ `raw/` แบ่งตามเรื่อง

| โฟลเดอร์ | มีอะไร | แก้ได้ไหม |
|---|---|---|
| `wiki/` | ไฟล์ที่คนเปิด: `schooldark-index.md` (แผนที่) · ผังต้นฉบับ `.drawio` ทุกเรื่อง (รวม `erd-by-claude.drawio` แท็บ v3 = ER ต้นฉบับ) · `books/` · `erd/` | ผัง + index แก้ได้ · `books/` **ห้ามแก้มือ** |
| `wiki/books/` | เล่ม proj1 ที่แปลงจาก Word: `final-report.md` + `images/` (ทีม B) · `team-a-final-proj1.md` · `team-c-final-proj1.md` + รูป · `team-a-cross-team-change-summary.md` | ห้ามแก้มือ (สคริปต์เขียนทับ) |
| `wiki/erd/` | `README.md` (ER อ่านอะไรก่อน) · `data-dict/` = data dictionary สามทีม (`README.md` อ่านก่อน · `data-dict-team-b.md` ครบทุกคอลัมน์ · `data-dict-team-a.md` / `-c.md` ฉบับเต็ม · `-short.md` ฉบับย่อดูไว · สคริปต์สร้าง ห้ามแก้มือ · ทีมอื่นแก้ตาราง = ส่งไฟล์มา `raw/erd/from-team-a/` · `from-team-c/`) · `to-other-teams/` = คำตอบทีม A · ภาพรวมสามทีม `wiki/erd-overview-3-teams.drawio` | ดู `wiki/erd/README.md` |
| `wiki/erd/decisions/` | **ผลตัดสินที่ผ่าน grill** (คนต้องรู้ว่าตกลงอะไรไปแล้ว): `team-b-db-merge-decisions-2026-12-13.md` · `erd-spec.md` (grill ER พ.ย. + ❓ ที่ยังไม่ตัดสิน) · `adr/` · grill รอบใหม่ให้เขียนผลลงที่นี่ | แก้ได้ เมื่อเจ้าของตัดสินเพิ่ม |
| `raw/` | ของที่คนไม่เปิด แบ่งตามเรื่อง: `erd/` `usecase/` `swimlane/` `user-journey/` `ai-workflow/` `system-architecture/` `present-proj1/` `books/word/` | **ห้ามแก้เนื้อ** · เพิ่มไฟล์ได้ |
| `raw/_ai/` | ของ AI: `schooldark-log.md` (ต่อท้ายอย่างเดียว) · `CONTEXT.md` · `handoff/` | **ข้อยกเว้น** AI อัปเดต log / CONTEXT ได้ · handoff เพิ่มได้ |
| `tools/` | สคริปต์ (แปลง Word · chen-slides · present-256 · erd-merge · usecase-docx · erd_v3_datadict) | ได้ |

ผังต้นฉบับใน `wiki/` ที่มีไฟล์น้อย ไม่ทำโฟลเดอร์ ใช้ชื่อเรื่องนำหน้าชื่อไฟล์แทน (ไม่ใส่วันที่หน้าชื่อ เพื่อให้เรียงตามเรื่อง):

| ไฟล์ใน `wiki/` | คืออะไร | ของเก่า / ฉบับส่งแล้วอยู่ |
|---|---|---|
| `usecase-merge-all.drawio` | use case ต้นฉบับ (แท็บ `all`) | `raw/usecase/` (`ver-present/` · `spec/` · `archive/`) |
| `swimlane.drawio` | swimlane ต้นฉบับ | `raw/swimlane/ver-present/` |
| `user-journey-student.drawio` · `user-journey-old-vs-new.drawio` | เส้นทางผู้ใช้ (ใช้ในเล่มและสไลด์) | `raw/user-journey/archive/` |
| `school-org-staff-structure.drawio` | ผังฝ่ายงาน/บุคลากรโรงเรียน + สีทีม A/B/C | — |
| `system-architecture.drawio` | สถาปัตยกรรมระบบ | `raw/system-architecture/` |
| `ai-workflow-unit3-how-we-work.drawio` · `ai-workflow-3.5.3.md` | ลำดับการทำงานร่วมกับ AI (เล่ม 3.5.3) | `raw/ai-workflow/ver-doc/` |

กติกาโฟลเดอร์:
1. `ver-doc/` (A4 ลงเล่ม) และ `ver-present/` (16:9 สไลด์) เป็น **ประวัติว่าเคยส่งอะไรไป** อยู่ใน `raw/<เรื่อง>/` · จะใช้ให้ export ใหม่จากต้นฉบับใน `wiki/` เสมอ · ถ้าจะเอาของในนั้นกลับเข้าต้นฉบับ เจ้าของเพิ่มมือ
2. `archive/` = เลิกใช้ อ่านอย่างเดียว · `spec/` = เอกสารประกอบที่ไม่ใช่ diagram
3. เรื่องใหม่: มี 1–2 ไฟล์ → วางที่ `wiki/<เรื่อง>-<ชื่อ>.drawio` · หลายไฟล์ → `wiki/<เรื่อง>/` · ของเก่าของเรื่องนั้น → `raw/<เรื่อง>/`
4. 1 ไฟล์ = ปลายทางเดียว (ต้นฉบับ / A4 / 16:9) · แท็บ = หน้าย่อยของปลายทางนั้น
5. copy แท็บระหว่างไฟล์: คัดก้อน `<diagram>` ทั้งก้อนตรงตัว ห้ามแก้ไฟล์ต้นทาง

## สีประจำทีม (ใช้ทุก diagram · สไลด์ · รายงาน)

ตกลง 2026-12-13 · ใช้ชุดนี้ทุกครั้งที่ต้องแยกว่าของชิ้นไหนเป็นของทีมไหน

| ทีม | ระบบ | สี | hex |
|---|---|---|---|
| A | บริหารจัดการงานวิชาการ | ฟ้าเขียว | `#2DD4BF` |
| B (ทีมเรา) | ข้อมูลหลัก งานทะเบียน รับสมัคร + IAM | แดง | `#F87171` |
| C | Student Care Track (ดูแลช่วยเหลือนักเรียน) | เหลือง | `#FACC15` |

ใน ER ทั้งระบบ (`materials/wiki/erd-by-claude.drawio` แท็บ v3) ใช้สีนี้แบบนี้:
- หัวตารางดำ `#1a1a1a` แปลว่าเกี่ยวกับการ merge ข้ามทีม · **สีชื่อตาราง** บอกว่าเป็นของทีมไหน (แดง = ตารางของเราที่ merge แล้ว · ฟ้าเขียว = ตารางของ A ที่เราเอามาใช้ · เหลือง = ของ C) · **ชื่อขาว** = ชนกันแน่แต่ยังไม่ได้ตกลง
- แถวคอลัมน์ที่ระบายพื้นสีทีม (ตัวหนังสือดำ) = คอลัมน์ที่เพิ่ม/เปลี่ยนเพราะทีมนั้นขอ
- ป้ายดำเหนือ/ใต้ตาราง บอกว่า merge มาจากตารางไหน หรือชนกับทีมไหน
- กล่อง "(เดิม)" พื้นส้มอ่อน ตัวเทา กรอบประ + เส้นประเทา = หน้าตาตารางของเราก่อน merge

## กติกา

- `materials/` คือที่กลางของคนและ AI ทุกตัว ไม่ใช่ของเครื่องมือตัวไหน · ของที่เกี่ยวกับ AI (handoff · tools · log) อยู่ที่นี่ ไม่เก็บไว้แค่ใน `.claude/` `.opencode/` หรือโฟลเดอร์ชั่วคราว
- **เล่มแก้ใน Word เท่านั้น** ห้ามแก้ `wiki/books/final-report.md` ตรง ๆ (สคริปต์เขียนทับทั้งไฟล์)
- แปลง Word → md: `materials/raw/books/word/` มีแต่เอกสารเล่มโครงงานเท่านั้น · เรียง `.docx` ตามเวลาแก้ล่าสุด เลือกไฟล์ใหม่สุด (ข้าม `~$*.docx` และ template) · ถ้าไม่มี .docx เล่ม ห้ามแปลง · `materials/raw/books/word/template-real-layout-proj1-doc-for-ai.docx` เป็นแค่ต้นแบบ layout/heading ไม่ใช่เล่ม ห้ามแปลง · บอกเจ้าของก่อนว่าจะแปลงไฟล์ไหน แล้วรัน
  `python materials/tools/convert_docx_to_md.py "materials/raw/books/word/<newest>.docx" materials/wiki/books/final-report.md materials/wiki/books/images`
- งานใหม่ / งานค้าง → `TODO.md` ที่ราก repo · handoff เขียนแค่ "ทำอะไรไป รู้อะไรมา" ไม่เก็บ todo · ชื่อ handoff `materials/raw/_ai/handoff/YYYY-MM-DD-topic.md`
- ย้าย/เพิ่มไฟล์ใน `materials/` → แก้แผนที่ในไฟล์นี้ + `materials/wiki/schooldark-index.md` แล้วต่อท้าย `materials/raw/_ai/schooldark-log.md`
- ไฟล์รอลบอยู่ `(delete this)/` ที่ราก repo (อยู่ใน `.gitignore` ไม่ขึ้น git)
- **data dict สามทีม** (`materials/wiki/erd/data-dict/` · plan 381 ฝั่งเลขา 2026-12-15): ห้ามแก้มือ แก้ต้นทางแล้วรันสคริปต์ (ดู `README.md` ในโฟลเดอร์) · บรรทัดที่ 3 ของทุกไฟล์ `data-dict-team-*.md` มี 2 วัน: `อัปเดตล่าสุด` = วันที่รันสคริปต์ · `บันทึกล่าสุด` = เวลาที่ไฟล์ต้นทางของทีมนั้นถูกบันทึก · **ก่อนตอบเรื่องตารางของทีม A / C ดูวัน `บันทึกล่าสุด` ก่อน ถ้าเก่า บอกเจ้าของว่าข้อมูลของทีมนั้นอาจไม่ล่าสุด และให้ทีมนั้นส่งไฟล์ล่าสุดมาวางที่ `materials/raw/erd/from-team-a/` · `from-team-c/`** · ดูไวใช้ `-short.md` ก่อน ฉบับเต็มเปิดเมื่อต้องการทุกคอลัมน์
- ห้าม commit / push ถ้าเจ้าของไม่สั่ง · ห้ามลบไฟล์ของคนอื่น
- คุยกับเจ้าของเป็นภาษาไทย ตรง ๆ สั้น ๆ · ก่อนตัดสินเรื่องใหญ่ ถามหนึ่งคำถามพร้อมตัวเลือกที่แนะนำ
