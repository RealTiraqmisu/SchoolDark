# คำตอบทีม C ถึงทีม Registry · รวมฐานข้อมูล `care` ↔ `registry`

> **จาก:** Team C ระบบดูแลช่วยเหลือนักเรียน · **ถึง:** Team B ระบบบริหารข้อมูลหลักและงานทะเบียน (Registry)
> **วันที่:** 18 ธันวาคม 2569
> **ตอบไฟล์:** `for-team-c-2026-12-16.md` ของทีม B
> **อ้างเอกสารทีม C:** `data-dic-teamC.md` ฉบับ 15 ธ.ค. 2569 (42 ตาราง · หลังตกลงตามไฟล์นี้เหลือ 37 ตาราง)

ความหมายของช่องสถานะ (เพิ่มจากของทีม B 1 แบบ)
- ✅ ตกลงแล้ว (ทีม C รับตามที่ทีม B เสนอ)
- 🟠 ทีม C เสนอกลับหรือขอเพิ่ม รอทีม B ตอบ
- 💬 ยังรอคำตอบ

## 0. สรุปสั้น

- รับทั้ง 2 ข้อที่ทีม B ตัดสินแล้ว (C-1, C-2)
- ตอบคำถามครบ 44 ข้อ · รับตามที่ทีม B เสนอ 32 ข้อ · เสนอกลับหรือขอเพิ่ม 9 ข้อ (A-6, A-7, H-3, H-4, H-5, S-4, S-6, R-1, R-5) · ยังรอ 3 ข้อ (N-3 รอทีม A · L-2 ให้ทีม B ตัดสิน · I-3 ทีม C จะแจ้งวัน)
- **เรื่องที่ต้องคุยกันก่อนเรื่องอื่น**
  1. **ตาราง ปพ. ทั้ง 4 ตารางเป็นของทีม B** (`document_type` `document_layout_version` `document_request` `education_document`) · ทีม C ช่วยทำงานจัดทำ ปพ.3–7 (UC15) และเขียนลงตารางของทีม B ผ่าน API · ต่างจากหัวข้อ 4 ของไฟล์ทีม B ที่จัด `document_request` `document_layout_version` เป็นของทีม C
  2. **I-1 / H-4** ทีม C ไม่ได้สิทธิ์ `SELECT` trigger ที่ต้องอ่านข้อมูลทีม B จึงทำงานไม่ได้ (trigger เรียก API ไม่ได้) ทีม C ย้ายการตรวจไป backend
  3. **A-6** ทีม C ต้องรู้ว่าใครเป็น **หัวหน้าระดับ** **ครูแนะแนว** และ **บุคลากรฝ่ายกิจการนักเรียน** ตอนนี้ยังไม่มีข้อมูลนี้ที่ทีมไหน
- หลังตกลงตามไฟล์นี้ ทีม C จะเหลือ **37 ตาราง** (ย้าย `parent_student_link` ตาม C-1 และตาราง ปพ. 4 ตาราง ไปทีม B · `registry_correction_request` ยังอยู่ที่ทีม C เป็นคิวสำรองตาม R-5) แล้วจะส่ง data dict ใหม่ไปที่ `materials/raw/erd/from-team-c/` ตาม I-4

## 1. ตรงกันแล้ว

ทีม C เห็นด้วยทุกข้อในหัวข้อ 1 ของทีม B · ยกเว้นตัวเลข FK ไป `registry` ที่จะเปลี่ยนหลังย้ายตาราง (ดูหัวข้อ 4)

## 2. ทีม B ตัดสินแล้ว ขอให้ทีม C แก้

| # | ขอแก้ | คำตอบทีม C | สถานะ |
|---|---|---|---|
| C-1 | บัญชีนักเรียนและผู้ปกครองอยู่ที่ทีม B · ย้าย `parent_student_link` ไป `registry` · ใช้ `is_primary_contact` แทน `is_primary` | **รับ** · ทีม C ตัด `parent_student_link` แล้วอ้าง FK ไปตารางผูกของทีม B แทน · ตัด `is_primary` ใช้ `student_guardian.is_primary_contact`<br>**ขอเพิ่ม 2 อย่างในตารางของทีม B**<br>1. นักเรียน 1 คนมีผู้ติดต่อหลักได้คนเดียว · UK `(student_id) WHERE is_primary_contact` (ของทีม C เดิมมี UK นี้อยู่)<br>2. ตารางผูกบัญชีผู้ปกครองกับนักเรียน UK `(user_id, student_id)` | ✅ |
| C-2 | `consent_record.guardian_id` เปลี่ยนชื่อเป็น `student_guardian_id` | **รับ** ไม่มีเหตุผลที่ต้องใช้ชื่อบทบาท | ✅ |

## 3. คำตอบรายข้อ

### 3.1 บัญชีนักเรียนและผู้ปกครอง

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| A-1 | นักเรียนทุกคนต้องมีบัญชีไหม | **ทุกคนที่สถานะ `studying`** ตามที่ทีม B เสนอ · นักเรียนทุกคนต้องตอบแบบประเมิน (SDQ / EQ / 9S Plus) และดูข้อมูลของตนเอง (UC3) | ✅ |
| A-2 | ผู้ปกครองที่มีลูกหลายคนใช้ 1 บัญชีใช่ไหม | **ใช่** 1 คน 1 บัญชี ผูกหลายนักเรียน · จับคู่จาก `citizen_id` ตามที่เสนอ | ✅ |
| A-3 | ผู้ปกครองหลักที่ตอบแบบประเมิน (UC9) เป็นคนเดียวกับผู้ติดต่อหลักไหม | **คนเดียวกัน** ใช้ `is_primary_contact` ค่าเดียว ไม่ต้องเพิ่มคอลัมน์ | ✅ |
| A-4 | ใครสร้างบัญชี เมื่อไหร่ | ทีม B สร้างตอนมอบตัว · ระหว่างที่ยังไม่มีบัญชี ความยินยอมใช้ `paper` | ✅ |
| A-5 | ช่วงที่ยังไม่มีบัญชีผู้ปกครอง UC ไหนทำงานไม่ได้ | 1. **UC10** ผู้ปกครองตอบ SDQ ฝ่ายผู้ปกครอง (รอบประเมินแรกของภาค) <br>2. **UC4–UC5** ผู้ปกครองให้ข้อมูลติดต่อ ยืนยันนัด และยืนยันว่าครูมาเยี่ยมจริง (รอบเยี่ยมบ้านแรกของภาค)<br>3. **UC3** ผู้ปกครองดูข้อมูลของลูก<br>4. **UC8** แจ้งผู้ปกครองเมื่อมีการบันทึกพฤติกรรม (ในระบบ · อีเมลยังส่งได้)<br>5. ความยินยอมแบบ `online`<br>**ขอให้บัญชีผู้ปกครองเสร็จก่อนเปิดรอบเยี่ยมบ้านและรอบประเมินแรกของภาคเรียนที่ 1** | ✅ |
| A-6 | บทบาท (`access_role`) ที่ทีม C ใช้ | ผู้อำนวยการ · รองผู้อำนวยการ · ผู้ดูแลระบบ · ครู · นักเรียน · ผู้ปกครอง · ครูประจำชั้นไม่ต้องเป็นบทบาท (ตกลง)<br>**ทีม C ยังต้องรู้อีก 3 กลุ่ม ซึ่งไม่ใช่บทบาทเข้าระบบ แต่เป็นหน้าที่**<br>1. **หัวหน้าระดับ** (`watch_threshold.notify_roles = grade_head`) แจ้งเมื่อนักเรียนเข้ากลุ่มเฝ้าระวัง<br>2. **ครูแนะแนว** (`notify_roles = guidance`) เหมือนข้างบน และรับเรื่องส่งต่อใน UC11<br>3. **บุคลากรฝ่ายกิจการนักเรียน** (`behavior_rule.recorder_roles = student_affairs`) บันทึกพฤติกรรมได้<br>เสนอ: ข้อ 2–3 ใช้ `department` + `job_detail` ของทีม B (ฝ่ายแนะแนว ฝ่ายกิจการนักเรียน) · ข้อ 1 ทีม B มีที่เก็บหัวหน้าระดับไหม ถ้าไม่มี ขอเพิ่ม เช่น ตารางหัวหน้าระดับต่อปี `(education_level_id, academic_year, employee_id)` | 🟠 |
| A-7 | `permission_key` ใหม่ที่ต้องการ | ร่างรายการตาม UC ในภาคผนวก ก (18 คีย์) · ทีม B ปรับรูปแบบชื่อให้ตรงกับของกลางได้ | 🟠 |
| A-8 | ชื่อ claim ใน JWT | `permissions` ตามที่เสนอ | ✅ |
| A-9 | นักเรียนอายุ 18 ขึ้นไปที่ยินยอมเองต้องมีบัญชีก่อนใช่ไหม | **ใช่** ตรงกับ A-1 · ถ้ายังไม่มีบัญชีใช้ `paper` | ✅ |

### 3.2 ข้อมูลที่ทีม C อ่านจากทีม B

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| H-1 | รายการคอลัมน์ของทีม B ที่ทีม C ใช้จริง | ดูภาคผนวก ข (แยกตามตาราง) และภาคผนวก ค (`source_field` ของหัวข้อเยี่ยมบ้าน) · อ้างผังทีม B ฉบับ 14-12 ถ้า v3 เปลี่ยนชื่อ แจ้งทีม C ได้เลย | ✅ |
| H-2 | นักเรียนพ้นสถานะ `studying` แจ้งหรือตรวจเอง | **ทีม C ตรวจเองเป็นรอบผ่าน API** (วันละครั้ง) ตามที่เสนอ · ขอ API "นักเรียนที่เปลี่ยนสถานะตั้งแต่วันที่ X" จาก `student_status_history` | ✅ |
| H-3 | ภาคเรียนปัจจุบันจาก `semester.is_current` ผ่าน API | **รับ** อ่านผ่าน API เป็นหลัก · ทีม C ขอเก็บสำเนาค่าล่าสุดไว้ใช้**เฉพาะตอนระบบของทีม B ล่ม** ไม่ใช้แทนค่าจริง | 🟠 |
| H-4 | `education_document.classroom_id` กับ `academic_year` ปีเดียวกัน ใครตรวจ | **ทีม B ตรวจ** เพราะ `education_document` ย้ายไปเป็นของทีม B (หัวข้อ 4) อยู่ schema เดียวกับ `classroom` และ `semester` จึงใช้ trigger ฝั่ง `registry` ได้เลย · ตรวจเพิ่มด้วยว่า `semester_id` อยู่ในปีเดียวกับเอกสาร | 🟠 |
| H-5 | ทีม C แก้ข้อมูลทีม B ตรงไหนบ้าง | **ข้อมูลทะเบียนไม่แก้** นอกจากคำขอแก้ทะเบียน (3.5) · ครูแก้ค่าในแบบบันทึกเยี่ยมบ้านของทีม C เท่านั้น<br>**แต่ทีม C เขียนตาราง ปพ. ของทีม B** เพราะทีม C ช่วยทำเอกสาร ปพ.3–7 ให้ทีม B โดยตรง ขอ API เขียน:<br>1. สร้างคำขอ ปพ.7 และเปลี่ยนสถานะคำขอ (`document_request`)<br>2. บันทึกเอกสารที่จัดทำ การลงนาม และการส่งมอบ (`education_document`)<br>3. บันทึกรูปแบบเอกสารที่ผู้ดูแลระบบตั้งค่า (`document_layout_version`) | 🟠 |

### 3.3 ครูประจำชั้น

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| G-1 | ยืนยันเลิกใช้ `TeacherResponsibility` | **ยืนยัน** ครูที่ปรึกษา = ครูประจำชั้น ไม่มีครูดูแลรายนักเรียนแยก · ส่วนหัวหน้าระดับและครูแนะแนวดู A-6 | ✅ |
| G-2 | ผูกครูต่อปีแทนต่อภาค | **รับ** · เปลี่ยนครูกลางปีแก้แถวเดิมได้ · ทีม C ย้ายกรณีช่วยเหลือที่ยังเปิดไปครูคนใหม่เอง (`support_case.owner_teacher_id`) · ขอให้มีวิธีรู้ว่าแถวถูกแก้ เช่น `updated_at` | ✅ |
| G-3 | API ที่ต้องการ | 2 ตัวตามที่เสนอ (นักเรียน → ครูประจำชั้น · ครู → นักเรียนที่ดูแล ในปีที่ระบุ) | ✅ |
| G-4 | ห้องที่มีครูประจำชั้นหลายคน ใครได้รับแจ้ง | **ทุกคนในห้องนั้น** | ✅ |

### 3.4 ผู้ลงนามและเอกสาร ปพ.

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| S-1 | ใช้รายชื่อผู้ลงนามจาก `registry.signatory` | **รับ** · อ่านผ่าน API ตอนออกเอกสาร · เก็บ snapshot ชื่อใน `education_document.signatures` (ตารางของทีม B ตามหัวข้อ 4) และเพิ่ม `signatory_id` ในแต่ละรายการ | ✅ |
| S-2 | รหัส `PP3`–`PP7` ใช้ค่าเดียวกับ `doc_signatory.doc_type` | **ได้** · `PP3` `PP4` `PP5` `PP6` `PP7` | ✅ |
| S-3 | หน้าตั้งผู้ลงนามอยู่ระบบไหน | **หน้าตั้งค่าของทีม B** | ✅ |
| S-4 | `signer_titles` ยังต้องเก็บที่ทีม C ไหม | **ไม่ต้อง ตัด `document_type.signer_titles`** · ขอให้ทีม B เพิ่ม `display_order` ใน `doc_signatory` เพราะลำดับลายเซ็นต่างกันตามชนิดเอกสาร (`signatory.display_order` เป็นลำดับรวม ไม่พอ) | 🟠 |
| S-5 | ชื่อ ที่อยู่ ตราโรงเรียนจาก `school_data` | **รับ** อ่านผ่าน API · ขอให้ทีม B เก็บไฟล์ตราโรงเรียนและทำ API คืนรูปตรา | ✅ |
| S-6 | ปพ.1 / ปพ.2 ใครทำ | **ทีม B** · ทีม C ทำเฉพาะ ปพ.3–7 (UC15) | 🟠 |

### 3.5 คำขอแก้ข้อมูลทะเบียน

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| R-1 | ตารางนี้อยู่ที่ไหน | **เลือก (ข) กล่องขาเข้าอยู่ที่ทีม B** · ทีม C เรียก API สร้างคำขอ · คอลัมน์ที่ทีม C ต้องส่ง: นักเรียน · `field_key` · ค่าเดิม · ค่าใหม่ · ผู้ขอ (`app_user`) · อ้างอิงฝั่ง C (`result_item_id` ไม่ต้องเป็น FK)<br>ทีม C ยังเก็บ `registry_correction_request` ไว้เป็น**คิวคำขอที่ส่งไม่สำเร็จ** ตาม R-5 | 🟠 |
| R-2 | ทีม C ต้องรู้ผลไหม | **ต้องรู้** ครูผู้ขออยากเห็นว่าแก้แล้วหรือถูกปฏิเสธ · ทีม C อ่านสถานะผ่าน API ตาม (ข) | ✅ |
| R-3 | รายการ `field_key` | ดูภาคผนวก ง | ✅ |
| R-4 | ฝั่งทีม B ใครรับเรื่อง ตอบภายในกี่วัน | เจ้าหน้าที่งานทะเบียน · ทีม C ไม่บังคับเวลา ขอแค่มีสถานะให้ครูเห็น | ✅ |
| R-5 | `exported` ยังต้องมีไหม | **เก็บไว้เป็นทางสำรอง** · ถ้าส่งคำขอเข้าทีม B ไม่ได้ (ระบบทีม B ล่มหรือ API ยังไม่เสร็จ) คำขอค้างในคิวของทีม C เป็น `pending` ผู้ดูแลระบบส่งออกเป็นไฟล์ให้งานทะเบียน แล้วเปลี่ยนเป็น `exported` · ไฟล์เป็นตาราง (CSV/Excel) คอลัมน์เดียวกับที่ส่งผ่าน API | 🟠 |

### 3.6 ไฟล์

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| F-1 | `file_object` กับ `student_document` แยกกัน | **ยืนยัน แยก** | ✅ |
| F-2 | MinIO ตัวเดียว bucket แยกต่อทีม | **รับ** | ✅ |
| F-3 | รูปนักเรียนบนบัตรมาจากไหน | **รับตามที่เสนอ** ทีม B ทำ API คืนรูปล่าสุด ทีม C เก็บ snapshot ลง `file_object` | ✅ |
| F-4 | ทีม C ต้องเปิดดูเอกสารมอบตัวไหม | **ไม่ต้อง** | ✅ |

### 3.7 แจ้งเตือนและอีเมล

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| N-1 | `notification` กับ `email_template` คนละเรื่อง | **ยืนยัน แยก** | ✅ |
| N-2 | อีเมลผู้รับอ่านจากไหน | **รับ** API รับ `user_id` คืนอีเมล | ✅ |
| N-3 | กระดิ่งแจ้งเตือนเดียวไหม | **(ก) แต่ละทีมเก็บของตัวเอง** UI ดึงมารวม · ทีม A ต้องเห็นด้วย | 💬 |
| N-4 | SMTP ตัวเดียวกันไหม | **รับ** ใช้ตัวเดียว · ใครดูแลคุยในวง | ✅ |

### 3.8 ประวัติและ log

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| L-1 | `change_log` กับ `activity_log` คนละเรื่อง | **ยืนยัน แยก** | ✅ |
| L-2 | ทีม B บันทึกการเปิดดูข้อมูลอ่อนไหวด้วยไหม | **ให้ทีม B ตัดสิน** · ถ้าทำ ใช้รูปแบบเดียวกับ `data_access_log` ของทีม C ได้ | 💬 |
| L-3 | ผู้อำนวยการดูประวัติแยกต่อทีม | **รับ** | ✅ |

### 3.9 สิทธิ์ฐานข้อมูลและ migration

| # | คำถาม | คำตอบทีม C | สถานะ |
|---|---|---|---|
| I-1 | ได้แค่ `USAGE` + `REFERENCES` ไม่ได้ `SELECT` | **รับ** · trigger ของทีม C ที่ต้องอ่านตารางทีม B ย้ายไปตรวจที่ backend ผ่าน API แทน<br>1. `consent_record` ตรวจว่าผู้ปกครองเป็นผู้ปกครองของนักเรียนคนนี้ (อ่าน `student_guardian`)<br>2. `generation_job` ตรวจว่าประเภทเอกสารตรงกับคำขอ ปพ.7 (อ่าน `document_request`)<br>ทีม B ไม่ต้องให้สิทธิ์ `SELECT` เพิ่ม<br>`REFERENCES` ที่ขอ: 7 ตารางตามหัวข้อ 4 (`classroom` ไม่ต้องแล้ว · เพิ่ม `document_request`) · ตารางผูกบัญชีตาม C-1 ไม่ต้อง เพราะไม่มีคอลัมน์ของทีม C ชี้ไป ทีม C ตรวจสิทธิ์ผู้ปกครองผ่าน API | ✅ |
| I-2 | ทีม B ไม่ลบนักเรียน/บุคลากร ทีม C กรองเอง | **รับ** | ✅ |
| I-3 | ต้องการ migration ฉบับแรกของ `registry` ภายในวันไหน | ทีม C ยังไม่กำหนดวัน · จะแจ้งในวง | 💬 |
| I-4 | ส่ง data dict ล่าสุดไปที่ `materials/raw/erd/from-team-c/` | **รับ** ทีม C จะส่งฉบับใหม่หลังแก้ตามไฟล์นี้ | ✅ |

## 4. ตารางที่เป็นของทีม C

ตกลงตามหัวข้อ 4 ของทีม B ยกเว้นตาราง ปพ.

**ย้ายไปทีม B**
- `parent_student_link` (C-1)
- ตาราง ปพ. ทั้ง 4 ตาราง: `document_type` `document_layout_version` `document_request` `education_document` · ทีม B เป็นเจ้าของ ทีม C ช่วยจัดทำ ปพ.3–7 และเขียนผ่าน API (H-5) · ทีม C ส่งคำนิยามตารางจาก `data-dic-teamC.md` (กลุ่ม 8.2–8.5) ให้ทีม B ใช้ได้เลย หลังตัด `signer_titles` (S-4)

**ยังเป็นของทีม C**
- `file_object` `change_log` `notification` (F-1, L-1, N-1)
- `registry_correction_request` เป็นคิวคำขอที่ส่งเข้าทีม B ไม่สำเร็จ (R-1, R-5)
- `student_card` (บัตรนักเรียน UC14)

ทีม C เหลือ **37 ตาราง**

**FK ไป `registry` หลังย้ายตาราง: 53 คอลัมน์ ชี้ 7 ตาราง** (เดิม 63 คอลัมน์)

| ตารางของทีม B | เดิม | ใหม่ | เปลี่ยนเพราะ |
|---|---|---|---|
| `app_user` | 36 | 31 | ตาราง ปพ. 4 คอลัมน์ และ `parent_student_link.parent_id` ย้ายไปทีม B |
| `student` | 14 | 11 | `parent_student_link` `document_request` `education_document` ย้ายไปทีม B |
| `semester` | 6 | 5 | `education_document` ย้ายไปทีม B |
| `academic_year` | 4 | 3 | `education_document` ย้ายไปทีม B |
| `student_guardian` | 1 | 1 | `consent_record.student_guardian_id` (C-2) |
| `employee` | 1 | 1 | ไม่เปลี่ยน |
| `classroom` | 1 | 0 | `education_document` ย้ายไปทีม B |
| `document_request` | – | 1 | `generation_job.request_id` (ใหม่) |

**เรื่องที่ต้องตกลงเพิ่มเพราะย้ายตาราง ปพ.** FK ข้าม schema ชี้ได้ทางเดียวจาก `care` ไป `registry` แต่ตาราง ปพ. เดิมมี 2 คอลัมน์ที่ชี้กลับมาที่ตารางของทีม C
1. `education_document.job_id` → `care.generation_job` (งานสร้างไฟล์ที่ออกเอกสารฉบับนี้)
2. `education_document.file_id` → `care.file_object` (ไฟล์ PDF ของเอกสาร)

ทีม C เสนอ: ข้อ 1 ตัดคอลัมน์ แล้วให้ทีม C เก็บลิงก์ฝั่งตัวเองแทน (`generation_job_item` ชี้ไป `registry.education_document`) · ข้อ 2 ทีม B เก็บไฟล์ ปพ. ในที่เก็บไฟล์ของทีม B เอง หรือเก็บรหัสไฟล์ของทีม C โดยไม่มี FK · ขอให้ทีม B เลือก

## ภาคผนวก ก · `permission_key` ที่ทีม C ขอ (ร่าง)

| permission_key | ใช้ใน | ใครได้ (ค่าเริ่มต้น) |
|---|---|---|
| `care.dashboard.view` | UC1 ดูภาพรวม | ผู้อำนวยการ · รองฯ · ครู · ผู้ดูแลระบบ |
| `care.student.view` | UC2 ดูข้อมูลนักเรียนรายบุคคล | ผู้อำนวยการ · รองฯ · ครู |
| `care.sensitive.view` | เปิดข้อมูลระดับ 3 (ผลประเมินสุขภาพจิต กรณีช่วยเหลือ ผลเยี่ยมบ้าน) | ครู (ระบบกรองเฉพาะนักเรียนที่ตนดูแล) · ผู้อำนวยการ |
| `care.self.view` | UC3 ดูข้อมูลของตนเอง | นักเรียน · ผู้ปกครอง |
| `care.home_visit.period.manage` | UC4 เปิดรอบเยี่ยมบ้าน | ผู้ดูแลระบบ |
| `care.home_visit.manage` | UC4–UC5 นัดหมายและบันทึกผล | ครู |
| `care.screening.record` | UC6 คัดกรอง | ครู |
| `care.behavior_rule.manage` | UC7 ตั้งค่ากฎพฤติกรรมและเกณฑ์เฝ้าระวัง | ผู้ดูแลระบบ · รองฯ |
| `care.behavior.record` | UC8 บันทึกพฤติกรรม | ครู (ระบบตรวจ `recorder_roles` ต่อ) |
| `care.assessment.setup` | UC9 ตั้งค่ารอบประเมิน | ผู้ดูแลระบบ |
| `care.assessment.respond` | UC10 ตอบแบบประเมิน | นักเรียน · ผู้ปกครอง · ครู |
| `care.case.manage` | UC11 ติดตามช่วยเหลือ | ครู |
| `care.trait.setup` | UC12 ตั้งค่าประเมินคุณลักษณะ | ผู้ดูแลระบบ |
| `care.trait.evaluate` | UC13 ประเมินคุณลักษณะ | ครู |
| `care.card.issue` | UC14 จัดทำบัตรนักเรียน | ผู้ดูแลระบบ |
| `care.document.issue` | UC15 จัดทำเอกสาร ปพ.3–7 | ผู้ดูแลระบบ |
| `care.document.request` | UC15 ครูขอ ปพ.7 | ครู |
| `care.document.layout.manage` | UC15 ตั้งค่ารูปแบบเอกสาร | ผู้ดูแลระบบ |

ผู้ดูแลระบบเห็นแค่จำนวน ไม่เห็นข้อมูลอ่อนไหวรายคน (ตามที่อาจารย์ให้แก้) จึงไม่ได้ `care.sensitive.view`

## ภาคผนวก ข · คอลัมน์ของทีม B ที่ทีม C ใช้ (อ่านผ่าน API ยกเว้นที่เป็น FK)

อ้างผังทีม B ฉบับ 14-12

| ตาราง | คอลัมน์ | ใช้ใน | ใช้ทำอะไร |
|---|---|---|---|
| `app_user` | `user_id`, `employee_id`, `access_role`, `is_active` (+ คอลัมน์บัญชีนักเรียน/ผู้ปกครองตาม C-1) | ทุก UC | ผู้ทำรายการ ผู้รับแจ้งเตือน · FK 31 คอลัมน์ |
| `employee` | `employee_id`, `title_th`, `first_name_th`, `last_name_th`, `email`, `phone_number` | UC5, UC8, UC11, UC15 | ชื่อครูบนแบบเยี่ยมบ้าน ครูผู้รับผิดชอบกรณี · FK 1 คอลัมน์ |
| `job_detail` | `employee_id`, `department_id`, `work_status` | UC8, UC11 | หาบุคลากรฝ่ายกิจการนักเรียนและแนะแนว (A-6) |
| `department` | `department_id`, `department_code`, `name`, `head_employee_id` | UC8, UC11 | รู้ว่าฝ่ายไหนคือฝ่ายกิจการนักเรียน/แนะแนว |
| `permission`, `user_permission` | `permission_key`, `user_id` | ทุก UC | สิทธิ์เข้าเมนู (ภาคผนวก ก) |
| `academic_year` | `academic_year`, `is_active` | UC7, UC8, UC12–UC15 | FK 3 คอลัมน์ |
| `semester` | `semester_id`, `academic_year`, `semester_no`, `start_date`, `end_date`, `is_current` | UC1, UC4, UC6, UC9, UC12, UC15 | รอบงานรายภาค · FK 5 คอลัมน์ |
| `education_level` | `education_level_id`, `level_code`, `level_name_th`, `education_stage_id` | UC1, UC9, UC14, UC15 | ชื่อชั้น กลุ่มเป้าหมายแบบประเมิน |
| `education_stage` | `education_stage_id`, `stage_name_th` | UC9, UC15 | แยก ม.ต้น ม.ปลาย |
| `classroom` | `classroom_id`, `academic_year`, `education_level_id`, `room_no`, `display_name` | UC1, UC9, UC14, UC15 | ชื่อห้อง |
| `student_class_history` | `student_id`, `classroom_id`, `class_no`, `start_date`, `end_date` | ทุก UC ที่แสดงห้อง | ห้องและเลขที่ปัจจุบัน |
| `classroom_homeroom_teacher` | `classroom_id`, `employee_id`, `academic_year` | UC1, UC4–UC6, UC8, UC10, UC11, UC13 | ครูที่ปรึกษา |
| `school_calendar` | `event_type = holiday`, `event_start_date`, `event_end_date`, `education_level_id` | UC4, UC11 | ไม่ให้นัดตรงวันหยุด |
| `student` | `student_id`, `student_code`, `prefix`, `first_name_th`, `last_name_th`, `first_name_en`, `last_name_en` | ทุก UC | ชื่อและรหัส · FK 11 คอลัมน์ |
| `student` | `citizen_id`, `dob`, `gender`, `nationality`, `ethnicity`, `religion` | UC5, UC9, UC11, UC14, UC15 | แบบเยี่ยมบ้าน · `dob` หาอายุสำหรับ SDQ และความยินยอม |
| `student` | `prev_school_name`, `prev_school_province`, `prev_degree`, `gpax` | UC5 | ประวัติการเรียนในแบบเยี่ยมบ้าน |
| `student` | `email`, `phone_number` | แจ้งเตือน | อีเมลนักเรียน |
| `student` | `entry_date`, `graduation_date`, `status` | ทุก UC, UC15 | เริ่มงานใหม่ได้เฉพาะ `studying` · วันเข้าเรียนและวันจบบน ปพ. |
| `student` | `extra_fields` | UC5 | ชื่อเล่น ความพิการ ความด้อยโอกาส (ถ้าทีม B เพิ่มช่อง) |
| `student_status_history` | `student_id`, `from_status`, `to_status`, `changed_at` | UC4, UC8, UC9, UC11 | ปิดงานเมื่อนักเรียนพ้นสถานะ (H-2) |
| `student_guardian` | `student_guardian_id`, `role`, `relationship`, `prefix`, `first_name_th`, `last_name_th`, `citizen_id`, `dob`, `phone_number`, `email`, `occupation`, `workplace`, `monthly_income`, `address_same_as`, `is_primary_contact` | UC2, UC4, UC5, UC9, UC10 | ผู้ติดต่อ แบบเยี่ยมบ้าน ผู้ตอบ SDQ · FK 1 คอลัมน์ |
| `student_address` | `address_type`, `house_no`, `moo`, `soi`, `street`, `sub_district_id`, `phone_number` | UC4, UC5 | ที่อยู่สำหรับไปเยี่ยมบ้าน |
| `sub_district`, `district`, `province` | ชื่อ รหัสไปรษณีย์ | UC4, UC5 | ที่อยู่เต็ม |
| `student_health` | `blood_type`, `weight`, `height`, `chronic_disease`, `drug_allergy`, `food_allergy` | UC5, UC6 | แบบเยี่ยมบ้าน · มิติสุขภาพในการคัดกรอง |
| `student_document` | รูปถ่ายล่าสุด (ผ่าน API ตาม F-3) | UC14 | รูปบนบัตร |
| `school_data` | `school_name_th`, `school_name_en`, ที่อยู่ · ตราโรงเรียน (S-5) | UC14, UC15 | หัวบัตรและเอกสาร ปพ. |
| `signatory` | `signatory_id`, `employee_id`, `prefix`, `name`, `position`, `display_order`, `is_active` | UC15 | ผู้ลงนาม ปพ. (S-1) |
| `doc_signatory` | `signatory_id`, `doc_type` (+ `display_order` ตาม S-4) | UC15 | ผู้ลงนามของแต่ละชนิดเอกสาร |
| `email_template` | `template_key`, `subject`, `body` | แจ้งเตือน | ไม่ใช้ (N-1 แยกกัน) · ถ้าใช้ SMTP ร่วม ทีม C มีเนื้อหาอีเมลของตัวเอง |

## ภาคผนวก ค · `visit_topic.source_field` (หัวข้อเยี่ยมบ้านที่เติมค่าจากทีม B)

| หัวข้อ | `source_field` | คอลัมน์ที่ใช้ |
|---|---|---|
| 1 ข้อมูลพื้นฐาน | `student` | `student_code`, `prefix`, `first_name_th`, `last_name_th` + `student_class_history.class_no` + ชื่อห้องจาก `classroom` |
| 2 ข้อมูลส่วนตัว | `student` | `citizen_id`, `dob`, `gender`, `nationality`, `ethnicity`, `religion` (ชื่อเล่นครูกรอกเอง จนกว่าทีม B จะเพิ่มใน `extra_fields`) |
| 3 ประวัติการเรียน | `student` | `prev_degree`, `prev_school_name`, `prev_school_province`, `gpax` |
| 4 สุขภาพ | `student_health` | `height`, `weight`, `blood_type`, `chronic_disease` |
| 5 ที่อยู่ | `student_address` | `address_type`, `house_no`, `moo`, `soi`, `street`, `sub_district_id` |
| 8 บิดาและมารดา | `student_guardian` | แถวที่ `role` = บิดา, มารดา: ชื่อ, `citizen_id`, `dob`, `phone_number`, `occupation`, `workplace`, `monthly_income` |
| 10 ผู้ปกครอง | `student_guardian` | แถวที่ `role` = ผู้ปกครอง: ชื่อ, `relationship`, `phone_number`, `occupation`, `monthly_income`, `address_same_as` |
| 42 ครูผู้เยี่ยม | `employee` | `title_th`, `first_name_th`, `last_name_th`, `phone_number` |

`screening_item.source_field` ใช้ `student_health` (มิติสุขภาพ) ที่เหลือมาจากทีม A หรือผลเยี่ยมบ้านของทีม C

## ภาคผนวก ง · `field_key` ที่ครูขอแก้ได้ (R-3)

คอลัมน์ที่ครูเห็นในแบบเยี่ยมบ้านและอาจพบว่าผิด

| ตาราง | คอลัมน์ |
|---|---|
| `student` | `prefix`, `first_name_th`, `last_name_th`, `citizen_id`, `dob`, `gender`, `nationality`, `ethnicity`, `religion`, `phone_number`, `email` |
| `student_address` | `house_no`, `moo`, `soi`, `street`, `sub_district_id`, `phone_number` |
| `student_guardian` | `prefix`, `first_name_th`, `last_name_th`, `relationship`, `citizen_id`, `dob`, `phone_number`, `email`, `occupation`, `workplace`, `monthly_income`, `address_same_as` |
| `student_health` | `blood_type`, `chronic_disease`, `drug_allergy`, `food_allergy` |

ไม่รวม `height` `weight` เพราะเป็นค่าตอนมอบตัว ค่าที่วัดใหม่ทีม C เก็บในผลเยี่ยมบ้านเอง
