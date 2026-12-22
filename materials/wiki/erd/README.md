# wiki/erd — ER อ่านอะไรก่อน

> จัด 2026-12-15 (plan 379 · 380 · นายจัดมือต่อ) · ผังต้นฉบับอยู่ข้างนอก `wiki/erd-by-claude.drawio` · โฟลเดอร์นี้มีแต่เอกสารประกอบ · ผลตัดสินที่ผ่าน grill อยู่ `decisions/` · ของเก่า ฉบับส่งแล้ว ของทีม A อยู่ `materials/raw/erd/`

## ลำดับอ่าน (คนหรือ AI ที่เพิ่งมา)

1. `decisions/team-b-db-merge-decisions-2026-12-13.md` — ทีม B ตัดสินอะไรไปแล้วตอนรวม DB กับทีม A และเพราะอะไร · ต่อด้วย `decisions/team-b-team-c-decisions-2026-12-18.md` (รวม DB กับทีม C)
2. `data-dict/README.md` — data dictionary สามทีม: ไฟล์ไหนมีอะไร · ข้อตกลงร่วม · ไฟล์ไหนยังเก่า · ทีมอื่นแก้ตารางทำยังไง
3. `../erd-overview-3-teams.drawio` — ภาพรวม ER สามทีม (ทุกตาราง + เส้น FK ข้ามทีม + เส้นดำคู่ที่ชน)
4. `../erd-by-claude.drawio` แท็บ "ER ทั้งระบบ (ต้นฉบับ · แก้ที่นี่ที่เดียว) v3" — ผังละเอียดของทีม B

## `data-dict/` — data dictionary สามทีม (plan 381 · แทนไฟล์เดิม 3 ไฟล์)

| ไฟล์ | คืออะไร | แก้มือได้ไหม |
|---|---|---|
| `data-dict/README.md` | อ่านก่อน: ไฟล์ไหนมีอะไร · ข้อตกลงร่วม · ไฟล์ไหนยังเก่า · flow เมื่อทีมอื่นแก้ | ได้ |
| `data-dict/data-dict-team-b.md` | ตารางของเราครบทุกคอลัมน์ (65 ตาราง · ใหม่กว่าผัง 8 ตาราง) | ไม่ได้ — รัน `tools/erd_v3_registry_dict.py` |
| `data-dict/data-dict-team-a.md` · `data-dict-team-c.md` | ฉบับเต็ม: ทุกตารางทุกคอลัมน์ของทีมนั้น | ไม่ได้ — รัน `tools/erd-overview/build_team_dicts.py` |
| `data-dict/data-dict-team-a-short.md` · `data-dict-team-c-short.md` | ฉบับย่อ ดูไว: FK ของทีมนั้นที่ชี้มาหาเรา (+ คอลัมน์ตารางที่ยังชน) | ไม่ได้ — รัน `tools/erd-overview/build_team_dicts.py` |
| `team-c-old-vs-new-2026-12-16.md` · `.drawio` | ทีม C ฉบับเดิม (เล่ม proj1) เทียบฉบับใหม่ (15 ธ.ค.) · ตาราง/คอลัมน์/FK ที่เปลี่ยน · drawio 1 แท็บต่อกลุ่ม (8 แท็บ) | ไม่ได้ — รัน `tools/erd-overview/compare_team_c_versions.py` |

## `to-other-teams/` — ของที่ส่งให้ทีมอื่น

| ไฟล์ | คืออะไร | แก้มือได้ไหม |
|---|---|---|
| `team-b-package-2026-12-22/` | **ชุดส่งทีม A ทั้งโฟลเดอร์** เริ่มที่ `README.md` ข้างใน · อีก 6 ไฟล์เป็นสำเนา แก้ที่ต้นฉบับแล้วคัดลอกทับ | แก้ได้เฉพาะ `README.md` |
| `team-b-summary-for-team-a-2026-12-22.md` | สรุปให้ทีม A: ทีม B แก้อะไรตามไฟล์ไหน · รายชื่อ 65 ตาราง · ไฟล์ที่ต้องส่ง | ได้ |
| `for-db-builder-2026-12-22.md` | **คนที่จะสร้างฐานข้อมูลสามทีมเริ่มที่นี่** (สมาชิกทีม A) · ลำดับสร้าง · กฎ · สิทธิ์ · จุดที่ยังไม่กำหนด | ได้ |
| `reply-to-team-a-2026-12-13.md` | คำตอบที่ส่งกลับทีม A (ตอบ `for-registry-team.md`) | ได้ |
| `reply-to-team-c-2026-12-16.md` | ไฟล์ตามงานกับทีม C (ไฟล์เดียว) · ถามไป 16 ธ.ค. · ทีม C ตอบ 18 ธ.ค. (`raw/erd/from-team-c/reply-to-team-b-2026-12-18.md`) · คำตอบและที่ทีม B ตอบกลับอยู่ในช่องเดียวกัน · หัวข้อ 5 ตาราง ปพ. ย้ายมาทีม B · หัวข้อ 6 สิ่งที่ทีม B รับปาก · ค้าง I-3 (เนยสดดูเอง) | ได้ |

## ที่อื่นที่เกี่ยวกับ ER

| ไฟล์ | คืออะไร |
|---|---|
| `../erd-by-claude.drawio` | **ผัง ER ต้นฉบับที่เดียว** (แท็บ v3) · แก้ที่นี่ แล้วรันสคริปต์สร้าง data dictionary ใหม่ |
| `../erd-overview-3-teams.drawio` | ER สามทีม (plan 381) · แท็บ 1 ภาพรวม (จัดเส้นมือแล้ว สคริปต์ไม่เขียนทับ) · แท็บ 2–4 รายละเอียด FK ภายในทีม A / B / C (`tools/erd-overview/build_detail_tabs.py`) |
| `decisions/team-b-team-c-decisions-2026-12-18.md` | ผลตัดสินรวม DB กับทีม C 18 ธ.ค. · หัวข้อ 3 รายการแก้ผัง 8 ข้อให้แชท ER |
| `decisions/erd-spec.md` · `decisions/adr/` | ผล grill ER ตั้งแต่ พ.ย. + ❓ ที่ยังไม่ตัดสิน · ADR 2 ข้อ |
| `materials/raw/erd/from-team-a/` | ของที่ทีม A ส่งมา: `for-registry-team.md` · `learning-area-teacher-learning-area.md` · `data-dict-academic.md` |

## ฉบับลงเล่ม / สไลด์ที่เคยส่ง — `materials/raw/erd/` (วาดจาก ER รุ่นก่อน v3 · จะใช้ให้ export ใหม่จากต้นฉบับ)

| ไฟล์ | คืออะไร |
|---|---|
| `ver-doc/erd-er-a4.drawio` | ER ขนาด A4 ลงเล่ม proj1 |
| `ver-doc/erd-hierarchical-chen-a4.drawio` | ER แบบ Chen ขนาด A4 (ต้นทางของสไลด์ Chen) |
| `ver-present/2026-11-16-erd-chen-slides.drawio` | ER แบบ Chen แบ่งเป็นสไลด์ 16:9 |
| `ver-present/2026-11-17-db-subject-areas.drawio` | สไลด์กลุ่มข้อมูลของ DB (subject areas) |

## `materials/raw/erd/archive/` — ไม่ใช้แล้ว (เก็บไว้ดูประวัติ)

| ไฟล์ | ทำไมเลิกใช้ |
|---|---|
| `erd-by-claude-before-plan370.drawio` · `erd-by-claude-before-plan377.drawio` · `erd-by-claude-before-plan378.drawio` | สำรองก่อนแก้ผังรอบนั้น ๆ |
| `data-dict-v3.md` · `data-dict-registry-v3.md` · `data-dict-proj1-snake.md` | data dict รุ่นก่อน plan 381 (ทีม A เคยอ้าง 2 ไฟล์แรก) · แทนด้วย `wiki/erd/data-dict/` 2026-12-15 |
| `erd-overview-before-black-lines.drawio` · `erd_v3_registry_dict-before-plan381.py` | สำรองก่อนแก้ plan 381 |
| `plan377-school-schedule-preview.png` · `plan378-preview.png` | ภาพตรวจผลตอนแก้ผัง |
| `erd-by-claude.md` · `erd-by-claude-guide.md` | คำอธิบาย + คู่มืออ่าน ER 18 ตาราง (2 พ.ย.) ก่อน v3 |
| `erd-types.md` | ชนิดข้อมูลที่ AI เดาไว้ 7 พ.ย. (ชื่อตารางแบบเก่า) · ตอนนี้ดู Type ใน `data-dict/data-dict-team-b.md` |
| `erd-narrative.md` | ร่างคำอธิบาย DB รายหมวดสำหรับเล่ม (8 พ.ย.) · เนื้อเล่มจริงอยู่ `wiki/books/final-report.md` |
| `data-dict-by-opencode.docx` · `data-dict-by-opencode-doc-layout.docx` · `erd-description-by-opencode-doc-layout.docx` | data dictionary + คำอธิบาย ER ที่ opencode ทำ 8 พ.ย. (ต้นทางของหัวข้อ 3.4.6 ในเล่ม) |
| `draft-erd-by-claude.drawio` · `erd-care.drawio` · `erd-care.png` · `data-dict-care-employee.md` · `old-data-dict.docx` · `erd-v2-explained.html` | ER/ data dictionary รุ่นแรก (5–10 พ.ย.) |
| `2026-11-16-erd-chen-slide-16x9.drawio` · `2026-11-16-erd-chen-slide1-sample.drawio` | ตัวลองสไลด์ Chen ก่อนได้ฉบับใน `ver-present/` |
