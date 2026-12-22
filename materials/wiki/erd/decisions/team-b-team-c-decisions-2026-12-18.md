# ทีม B · ผลตัดสินเรื่องรวม DB กับทีม C และงานที่ต้องทำ

> **วันที่:** 18 ธันวาคม 2569
> **ที่มา:** ทีม B ถาม `wiki/erd/to-other-teams/reply-to-team-c-2026-12-16.md` → ทีม C ตอบ `raw/erd/from-team-c/reply-to-team-b-2026-12-18.md` → ทีม B ตอบต่อในไฟล์ถามเดิม (ไฟล์ตามงานไฟล์เดียว · ช่อง "ทีม B ตอบกลับ")
> **งานจริงติดตามที่ `TODO.md` (ราก repo)** · ไฟล์นี้เก็บแค่ว่าตัดสินอะไรไป เพราะอะไร · คำถามและคำตอบรายข้อดูไฟล์ถาม

## 1. ตัดสินแล้ว

| เรื่อง | ตัดสิน | เหตุผล |
|---|---|---|
| บัญชีนักเรียนและผู้ปกครอง (X-1 · C-1) | ทีม B ถือบัญชีทั้งหมด + ตารางผูกบัญชีผู้ปกครองกับนักเรียน (ย้ายจาก `care.parent_student_link`) · ผู้ติดต่อหลักใช้ `student_guardian.is_primary_contact` | นายตัดสิน 16 ธ.ค. · ทีม C รับ 18 ธ.ค. |
| UK ที่ทีม C ขอเพิ่ม (C-1) | `student_guardian (student_id) WHERE is_primary_contact` · ตารางผูกบัญชี `(user_id, student_id)` | นักเรียน 1 คนมีผู้ติดต่อหลักคนเดียว · ผูกซ้ำไม่ได้ |
| ครูที่ปรึกษา (X-2 · G-1) | ใช้ `classroom_homeroom_teacher` ของทีม B · ทีม C ตัด `TeacherResponsibility` แล้ว · เพิ่ม `updated_at` (G-2) | ทีม C ยืนยัน |
| ตาราง ปพ. 4 ตาราง | `document_type` `document_layout_version` `document_request` `education_document` เป็นของทีม B · ทีม C ทำ ปพ.3–7 และเขียนผ่าน API · ตัด `signer_titles` | นายเลือก 18 ธ.ค. · ปพ. เป็นเอกสารทะเบียน ทีม B มี `signatory` และทำ ปพ.1/ปพ.2 อยู่แล้ว |
| FK ย้อนกลับจากตาราง ปพ. | ตัด `education_document.job_id` · `education_document.file_id` เก็บรหัสไฟล์ของทีม C ไม่มี FK | นายเลือก 18 ธ.ค. · FK ข้าม schema ชี้ได้ทางเดียว `care` → `registry` |
| หัวหน้าระดับ (A-6) | ตารางใหม่ `grade_level_head (education_level_id, academic_year, employee_id, role)` · `role` = `head` / `deputy` · UK `(education_level_id, academic_year, role)` และ `(education_level_id, academic_year, employee_id)` | นายเลือก 18 ธ.ค. · หัวหน้า 1 รอง 1 ต่อระดับต่อปี · เป็นหน้าที่รายปีแบบครูประจำชั้น · ไม่รวมใน `department` (ผูกระดับชั้นและปีด้วย FK ไม่ได้ ประวัติรายปีหาย ชนกับฝ่ายที่ครูสังกัดจริง) · ไม่รวมในกลุ่มสาระ (เป็นของทีม A และแบ่งตามวิชา) · performance เท่ากัน (~6 แถวต่อปี) |
| ครูแนะแนว · ฝ่ายกิจการนักเรียน (A-6) | ใช้ `department` + `job_detail` | ไม่ต้องเพิ่มตาราง |
| ผู้ลงนาม (S-1–S-4) | ใช้ `signatory` `doc_signatory` ของทีม B ที่เดียว · รหัส `PP3`–`PP7` · เพิ่ม `doc_signatory.display_order` | ลำดับลายเซ็นต่างกันตามชนิดเอกสาร |
| ปพ.1 / ปพ.2 (S-6) | ทีม B ทำ (UC-REG-08) | ทีม B เคยถามว่าเป็นของทีม A คือเข้าใจผิดเอง |
| คำขอแก้ทะเบียน (R-1–R-5) | กล่องขาเข้า `registry.registry_correction_request` ที่ทีม B · ทีม C เรียก API สร้างและอ่านสถานะ · ทีม C เก็บตารางชื่อเดียวกันใน `care` เป็นคิวสำรอง (`exported` เป็นไฟล์ CSV/Excel) | ทีม C เลือก (ข) |
| ไฟล์ แจ้งเตือน log (X-4–X-6) | แยกกันโดยตั้งใจ: `file_object` ≠ `student_document` · `notification` ≠ `email_template` · `change_log` ≠ `activity_log` · MinIO ตัวเดียว bucket แยก · SMTP ตัวเดียว | หน้าที่ต่างกัน ทีม C ยืนยัน |
| log การเปิดดูข้อมูลอ่อนไหว (L-2) | ทีม B ทำ รูปแบบเดียวกับ `care.data_access_log` | นายเลือก 18 ธ.ค. · PDPA |
| สิทธิ์ DB (I-1) | ทีม C ได้ `USAGE` + `REFERENCES` 7 ตาราง (`app_user` `student` `semester` `academic_year` `student_guardian` `employee` `document_request`) · ไม่ได้ `SELECT` | trigger ที่ต้องอ่านทีม B ย้ายไปตรวจที่ backend |
| ข้อที่ทีม C รับตามที่เสนอ | A-1–A-5 · A-8 · A-9 · H-1 · H-2 · G-3 · G-4 · S-1–S-3 · S-5 · R-2–R-4 · F-1–F-4 · N-1 · N-2 · N-4 · L-1 · L-3 · I-2 · I-4 | ดูไฟล์ถาม |

## 2. ยังต้องตัดสิน

- ✅ **N-3** กระดิ่งแจ้งเตือน: (ก) แต่ละทีมเก็บเอง UI ดึงมารวม · ทีม A ตกลงแล้ว 22 ธ.ค.
- ✅ **C2-1** ผลคุณลักษณะสำหรับ ปพ.1: ทีม C สรุปผลทั้งปี แล้วส่งผลรายข้อและผลรวมผ่าน API · ตกลง 22 ธ.ค.
- ✅ **C2-2** เกรดสำหรับ ปพ.3–7: ทีม C เรียก API ของทีม A เอง · ตกลง 22 ธ.ค.
- **I-3** วัน migration ฉบับแรก: เนยสดดูเอง (22 ธ.ค.) · ตกลงแล้วว่าสมาชิกทีม A 1 คนรันทั้งสาม schema (ยังไม่ระบุชื่อ)
- ✅ **C2-3** ชื่อ `registry_correction_request` ซ้ำสอง schema: ทีม C จะเปลี่ยนชื่อคิวสำรองฝั่งตัวเอง (ทีม B เสนอ `correction_request_outbox`) · ตกลง 22 ธ.ค. · ตรวจตอนได้ data dict 37 ตาราง

## 3. งานแก้ผังทีม B (ส่งให้แชท ER · ห้ามแก้ `erd-by-claude.drawio` จากที่อื่น)

1. เพิ่มตาราง ปพ. 4 ตาราง ใช้นิยามจาก `raw/erd/from-team-c/data-dic-teamC.md` กลุ่ม 8.2–8.5 · ตัด `document_type.signer_titles` · ตัด `education_document.job_id` · `education_document.file_id` ไม่มี FK · คอลัมน์ที่เคยชี้ `registry` เป็น FK ภายใน schema แล้ว
2. เพิ่ม `grade_level_head` (หัวข้อ 1)
3. เพิ่มตารางผูกบัญชีผู้ปกครองกับนักเรียน (จาก `care.parent_student_link`) UK `(user_id, student_id)` · `student_guardian` partial UK ผู้ติดต่อหลัก · `app_user` รองรับบัญชีนักเรียนและผู้ปกครอง
4. เพิ่ม `registry_correction_request` (กล่องขาเข้า · คอลัมน์ตาม R-1)
5. เพิ่ม log การเปิดดูข้อมูลอ่อนไหว (แบบ `data_access_log`)
6. `doc_signatory.display_order` · `classroom_homeroom_teacher.updated_at` · ที่เก็บไฟล์ตราใน `school_data`
7. ป้ายในผัง: X-1 (`app_user` 2 ป้าย) · X-2 (`classroom_homeroom_teacher`) · X-3 (`student_guardian`) เปลี่ยนเป็น ✓ ใช้ของทีม B · X-4–X-6 (`student_document` `activity_log` `email_template`) เปลี่ยนเป็น ✓ แยกกันโดยตั้งใจ และใช้ชื่อตารางทีม C แบบใหม่ `file_object` `change_log` `notification`
8. กล่องหมายเหตุ ② ตัดทั้งหมด (ไม่มีตารางชนค้าง) · ④ ตัด TeacherResponsibility ParentStudentLink RegistryCorrectionRequest (ย้ายเข้าผังแล้วหรือไม่มีแล้ว)

## 4. งานอื่นที่ตามมา

- Internal API ที่รับปากทีม C 10 ตัว (หัวข้อ 6 ของไฟล์ถาม) → รวมในงาน B8
- บัญชีผู้ปกครองต้องเสร็จก่อนเปิดรอบเยี่ยมบ้านและรอบประเมินแรกของภาคเรียนที่ 1 (A-5)
- รอทีม C ส่ง data dict ฉบับ 37 ตาราง (22 ธ.ค. ทีม C ยังแก้ไม่เสร็จ) → แก้ parser `tools/erd-overview/build_team_dicts.py` แล้วรันใหม่ · รันสคริปต์เทียบโดยตั้งต้นฉบับ 15 ธ.ค.
