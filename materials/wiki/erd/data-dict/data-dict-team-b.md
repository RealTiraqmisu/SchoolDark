# Data Dictionary ทีม B · schema `registry` (ระบบบริหารข้อมูลหลักและงานทะเบียน)

**อัปเดตล่าสุด:** 2026-12-22 · ต้นทาง: ผัง `erd-by-claude.drawio` บันทึกล่าสุด 2026-12-15 23:28

> **ไฟล์หลักของทีม B** · สร้างจากแท็บ ER v3 ใน `materials/wiki/erd-by-claude.drawio` ด้วยสคริปต์ `materials/tools/erd_v3_registry_dict.py` เมื่อ 2026-12-22 · **ห้ามแก้มือ** แก้ที่ผังแล้วรันสคริปต์
> ข้อตกลง PK / ชนิดข้อมูล / FK ข้าม schema · รายการตารางที่ยังชน · วิธีอัปเดตเมื่อทีมอื่นแก้ → `README.md` ในโฟลเดอร์นี้
> ทีมอื่นอ้างตารางเราที่คอลัมน์ไหน → `data-dict-team-a-short.md` · `data-dict-team-c-short.md` (ดูไว) · ทุกคอลัมน์ของทีมอื่น → `data-dict-team-a.md` · `data-dict-team-c.md` · ภาพรวม → `materials/wiki/erd-overview-3-teams.drawio`

ช่อง Key: PK = คีย์หลัก · FK = คีย์นอก · UK = ห้ามซ้ำ (แถวที่ชื่อขึ้นต้นด้วยวงเล็บ = ห้ามซ้ำแบบหลายคอลัมน์)
ชนิดหรือข้อบังคับที่มี † = ทีม B เสนอเอง ยังไม่เคยอยู่ในเล่ม
🆕 = ตกลงแล้ว 18 ธ.ค. 2569 แต่ยังไม่ได้วาดในผัง `erd-by-claude.drawio` · ไฟล์นี้จึงใหม่กว่าผัง
ชนิดที่ไม่มี `NOT NULL` หรือ `NULL` และ `VARCHAR` ที่ไม่มีความยาว = ยังไม่กำหนด

**ตารางที่ไม่อยู่ในไฟล์นี้**
- ตารางลาและบัตรสาย 6 ตาราง ทีม B ไม่ทำแล้ว (ย้ายไปแท็บ "พักไว้" ในไฟล์ drawio)
- ของทีม A: `learning_area` · `teacher_learning_area` · `teacher_subject` · `semester_setting` อยู่ schema `academic`

## 1. รายชื่อตาราง (65 ตาราง)

| # | ตาราง | คำอธิบาย | merge กับทีม A | ทีม A อ้าง | ทีม C อ้าง |
|---|---|---|---|---|---|
| 1 | `admission_round` | รอบรับสมัครของแต่ละปีการศึกษา ปีหนึ่งมีได้หลายรอบ เช่น สอบรอบห้องพิเศษ (SMIP, SMT, CHIP, etc.) และสอบรอบห้องธรรมดา · กำหนดการทั้ง 6 วันอยู่ที่รอบ (เปิดคนละวันให้เปิดเป็นรอบใหม่) |  |  |  |
| 2 | `admission_course_plan` | แผนการเรียนที่เปิดรับต่อรอบ เก็บจำนวนที่รับ ระเบียบ และค่าสมัครของแต่ละแผน (ค่าสมัครต่างกันได้แม้สอบรอบเดียวกัน) |  |  |  |
| 3 | `application` | ใบสมัครแต่ละใบ เป็น log ข้อมูล ณ วันยื่น ติดตามสถานะ |  |  |  |
| 4 | `applicant_address` | ที่อยู่ผู้สมัคร ตามทะเบียนบ้านและปัจจุบัน |  |  |  |
| 5 | `applicant_guardian` | บิดา มารดา ผู้ปกครองของผู้สมัคร ช่องทางติดต่อ |  |  |  |
| 6 | `applicant_health` | ข้อมูลสุขภาพของผู้สมัคร 1 แถวต่อใบสมัคร |  |  |  |
| 7 | `application_document` | เอกสารแนบใบสมัคร และผลตรวจของเจ้าหน้าที่ |  |  |  |
| 8 | `application_status_history` | ประวัติการเปลี่ยนสถานะ ใช้ย้อนกลับรายการ |  |  |  |
| 9 | `exam_room` | ห้องสอบของแต่ละรอบ ชี้ไปห้องกายภาพที่ใช้สอบ |  |  |  |
| 10 | `student` | นักเรียนที่มอบตัวแล้ว ข้อมูลตัวบุคคล สถานะ การจำหน่ายออก | ✓ | 8 | 11 |
| 11 | `student_address` | ที่อยู่นักเรียน คัดลอกจากใบสมัครตอนมอบตัว |  |  |  |
| 12 | `student_health` | สุขภาพนักเรียน คัดลอกจากใบสมัครตอนมอบตัว |  |  |  |
| 13 | `student_guardian` | ผู้ปกครองของนักเรียน คัดลอกจากใบสมัคร ไม่มีตารางคั่น |  |  | 1 |
| 14 | `student_document` | เอกสารของนักเรียน คัดลอกจากเอกสารใบสมัครตอนมอบตัว |  |  |  |
| 15 | `student_status_history` | ประวัติการเปลี่ยนสถานะนักเรียน ใช้ย้อนกลับรายการ |  |  |  |
| 16 | `student_class_history` | ประวัติห้องของนักเรียน เริ่ม-สิ้นสุด เลขที่ | ✓ |  |  |
| 17 | `classroom` | ห้องเรียนต่อปีการศึกษา ระดับชั้น เลขห้อง | ✓ | 1 |  |
| 18 | `classroom_homeroom_teacher` | ครูประจำชั้นของห้อง ห้องหนึ่งหลายครู ครู 1 ห้องต่อปี | ✓ |  |  |
| 19 | `school_data` | ข้อมูลโรงเรียน (โรงเรียนเดียว มีแถวเดียว) · ตัดรหัส สพฐ. |  |  |  |
| 20 | `education_stage` | ช่วงชั้น เช่น มัธยมต้น มัธยมปลาย ใช้ร่วมระดับชั้นและแผนการเรียน | ✓ | 2 |  |
| 21 | `education_level` | ระดับชั้นแถวละชั้น (ม.1–ม.6 อนาคตประถม) ใช้ร่วมสองฝั่ง · เลื่อนชั้นผ่านชั้นถัดไป | ✓ | 4 |  |
| 22 | `academic_year` | ปีการศึกษา ใช้ร่วมสองฝั่ง · โรงเรียนเดียว ไม่มี schoolID | ✓ | 2 | 3 |
| 23 | `semester` | ภาคเรียนของปีการศึกษา · ภาคที่ 1, 2 ห้ามซ้ำในปีเดียวกัน | ✓ | 6 | 5 |
| 24 | `school_schedule` | เวลาเข้า-ออกโรงเรียนและวันเรียน แยกตามระดับชั้น แผนการเรียน รายภาค |  |  |  |
| 25 | `school_calendar` | ปฏิทินโรงเรียน: เหตุการณ์ในปีการศึกษา | ✓ |  |  |
| 26 | `study_program` | แผนการเรียนในระดับการศึกษาหนึ่ง แถวเดียวถาวร | ✓ | 1 |  |
| 27 | `school_room` | ห้องกายภาพ ชื่อ อาคาร ชั้น ความจุ สเปกห้องสอบ | ✓ | 3 |  |
| 28 | `building` | อาคารของโรงเรียน ห้องกายภาพชี้มาที่นี่ จำนวนห้องนับจาก SchoolRoom | ✓ |  |  |
| 29 | `country` | ประเทศ (ข้อมูลอ้างอิงสำหรับที่อยู่) |  |  |  |
| 30 | `province` | จังหวัด |  |  |  |
| 31 | `district` | อำเภอ/เขต |  |  |  |
| 32 | `sub_district` | ตำบล/แขวง |  |  |  |
| 33 | `field_definition` | ตั้งค่าช่องในฟอร์ม (เปิด/ปิด · บังคับกรอก · ชื่อที่แสดง · ลำดับ) ไม่ใช่ตัวข้อมูลผู้สมัคร คำตอบเก็บในคอลัมน์ของ Application / Student ตาม fieldKey |  |  |  |
| 34 | `student_column_setting` | ตั้งว่าหน้ารายชื่อนักเรียนโชว์คอลัมน์ไหน ข้อมูลจริงอยู่ในตาราง Student |  |  |  |
| 35 | `email_template` | แบบร่างอีเมลสำเร็จรูปสำหรับแจ้งผลผู้ปกครอง |  |  |  |
| 36 | `system_setting` | ค่าตั้งค่าระบบ เช่น รูปแบบรหัสนักเรียน |  |  |  |
| 37 | `activity_log` | ประวัติการทำรายการของเจ้าหน้าที่ |  |  |  |
| 38 | `employee` | ข้อมูลหลักของบุคลากร/ครู (ตารางแม่ของตารางบุคลากรทุกตาราง) | ✓ | 8 | 1 |
| 39 | `education` | ประวัติการศึกษาของบุคลากร (1 คนมีได้หลายแถว) |  |  |  |
| 40 | `royal_decoration` | เครื่องราชอิสริยาภรณ์ที่บุคลากรได้รับ |  |  |  |
| 41 | `license` | ใบอนุญาต/ใบประกอบวิชาชีพของบุคลากร |  |  |  |
| 42 | `toeic_score` | ผลสอบ TOEIC ของบุคลากร |  |  |  |
| 43 | `job_detail` | ข้อมูลการทำงาน/ตำแหน่งของบุคลากร | ✓ |  |  |
| 44 | `training` | ประวัติการอบรม/ศึกษาดูงานของบุคลากร |  |  |  |
| 45 | `family_member` | สมาชิกครอบครัวของบุคลากร |  |  |  |
| 46 | `address` | ที่อยู่บุคลากร (1 คนหลายที่อยู่ แยกประเภท) · ต้องมีตำบลหรือที่อยู่เต็มอย่างน้อยหนึ่งช่อง |  |  |  |
| 47 | `staff_type` | ประเภทบุคลากร เช่น ข้าราชการครู ครูอัตราจ้าง ผู้บริหาร เจ้าหน้าที่ (หน้า ตั้งค่า > บุคลากร) |  |  |  |
| 48 | `position` | ตำแหน่ง เช่น ครูผู้ช่วย ครูชำนาญการ ผู้อำนวยการ | ✓ |  |  |
| 49 | `position_staff_type` | ตำแหน่งหนึ่งอยู่ได้หลายประเภทบุคลากร |  |  |  |
| 50 | `department` | ฝ่ายงานของโรงเรียน เช่น ฝ่ายทะเบียน ฝ่ายกิจการนักเรียน มีหัวหน้าได้ (ไม่บังคับ) · กลุ่มสาระใช้ academic.learning_area ของทีม A | ✓ |  |  |
| 51 | `staff_work_time` | เวลาทำงานปกติของบุคลากร ทั้งโรงเรียนมีแถวเดียว (วันเวลาเข้าออกงาน) |  |  |  |
| 52 | `shift` | กะพิเศษ เช่น เวรรถโรงเรียน เวรกลางคืน (กะที่เลยเที่ยงคืน เวลาสิ้นสุดน้อยกว่าเวลาเริ่ม) |  |  |  |
| 53 | `app_user` | ผู้ใช้งานระบบ 1 บุคลากรมีได้ 1 บัญชี ชื่อและตำแหน่งดึงจาก Employees | ✓ | 18 | 22 |
| 54 | `permission` | สิทธิ์การใช้งานแต่ละอย่าง (8 รายการ รวม academic_teach · academic_manage ที่ทีม A ขอ) · ตารางสิทธิ์ตามบทบาทเขียนอยู่ในโค้ด ไม่ได้อยู่ในฐานข้อมูล | ✓ |  |  |
| 55 | `user_permission` | สิทธิ์รายบุคคลของผู้ใช้ (1 แถว = ให้สิทธิ์ 1 อย่าง) |  |  |  |
| 56 | `signatory` | ผู้ลงนามในเอกสาร ชื่อและตำแหน่งที่พิมพ์ลงเอกสาร ผูกกับบุคลากรได้ (ว่าง = บุคคลภายนอก) |  |  |  |
| 57 | `doc_signatory` | เอกสารชนิดไหนให้ใครลงนามได้ (หนึ่งชนิดมีได้หลายคน) |  |  |  |
| 58 | `document_type` 🆕 | ประเภทเอกสาร ปพ. (ย้ายจากทีม C) |  |  |  |
| 59 | `document_layout_version` 🆕 | รูปแบบเอกสาร ปพ. ที่ผู้ดูแลระบบตั้งค่า (ย้ายจากทีม C) |  |  |  |
| 60 | `document_request` 🆕 | คำขอจัดทำ ปพ.7 (ย้ายจากทีม C) |  |  | 1 |
| 61 | `education_document` 🆕 | เอกสาร ปพ. 1 ฉบับ (ย้ายจากทีม C · ทีม C เขียนผ่าน API) |  |  | 1 |
| 62 | `grade_level_head` 🆕 | หัวหน้าระดับและรองหัวหน้าระดับ ต่อระดับชั้นต่อปีการศึกษา |  |  |  |
| 63 | `parent_student_link` 🆕 | ผูกบัญชีผู้ปกครองกับนักเรียน (ย้ายจากทีม C) |  |  |  |
| 64 | `registry_correction_request` 🆕 | กล่องขาเข้าของคำขอแก้ข้อมูลทะเบียน ทีม C สร้างผ่าน API (R-1) |  |  |  |
| 65 | `data_access_log` 🆕 | ประวัติการเปิดดูข้อมูลอ่อนไหวของทีม B (PDPA) รูปแบบเดียวกับ `care.data_access_log` (L-2) |  |  |  |

## 2. พจนานุกรมข้อมูล

### ตารางงานรับสมัครนักเรียน

#### 1. admission_round

รอบรับสมัครของแต่ละปีการศึกษา ปีหนึ่งมีได้หลายรอบ เช่น สอบรอบห้องพิเศษ (SMIP, SMT, CHIP, etc.) และสอบรอบห้องธรรมดา · กำหนดการทั้ง 6 วันอยู่ที่รอบ (เปิดคนละวันให้เปิดเป็นรอบใหม่)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| admission_round_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรอบรับสมัคร |
| academic_year | FK | INTEGER | `academic_year` | ปีการศึกษา |
| name |  | VARCHAR |  | ชื่อรอบ |
| apply_start |  | DATE |  | วันเปิดรับสมัคร |
| apply_end |  | DATE |  | วันปิดรับสมัคร |
| exam_date |  | DATE |  | วันสอบ |
| announce_date |  | DATE |  | วันประกาศผล |
| report_date |  | DATE |  | วันรายงานตัว |
| enroll_date |  | DATE |  | วันมอบตัว |
| is_open |  | BOOLEAN |  | เปิดรับอยู่ไหม |
| created_at |  | TIMESTAMPTZ |  | วันที่สร้าง |

#### 2. admission_course_plan

แผนการเรียนที่เปิดรับต่อรอบ เก็บจำนวนที่รับ ระเบียบ และค่าสมัครของแต่ละแผน (ค่าสมัครต่างกันได้แม้สอบรอบเดียวกัน)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| admission_course_plan_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสแผนการเรียน |
| admission_round_id | FK | INTEGER | `admission_round` | อยู่ในรอบรับสมัครไหน |
| study_program_id | FK | INTEGER | `study_program` | แผนการเรียนไหน |
| capacity |  | INTEGER |  | จำนวนที่รับ |
| regulations |  | TEXT |  | ระเบียบการรับสมัคร |
| fee_amount |  | NUMERIC |  | ค่าสมัคร |

#### 3. application

ใบสมัครแต่ละใบ เป็น log ข้อมูล ณ วันยื่น ติดตามสถานะ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| application_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสใบสมัคร |
| applicant_code | UK | VARCHAR |  | รหัสผู้สมัคร |
| citizen_id |  | VARCHAR |  | รหัสบัตรประชาชน |
| prefix |  | VARCHAR |  | คำนำหน้า |
| first_name_th |  | VARCHAR |  | ชื่อ |
| last_name_th |  | VARCHAR |  | นามสกุล |
| first_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR |  | นามสกุล (อังกฤษ) |
| dob |  | DATE |  | วันเกิด |
| gender |  | VARCHAR |  | เพศ |
| email |  | VARCHAR |  | อีเมลผู้สมัคร |
| phone_number |  | VARCHAR |  | เบอร์ผู้สมัคร |
| ethnicity |  | VARCHAR |  | เชื้อชาติ |
| nationality |  | VARCHAR |  | สัญชาติ |
| religion |  | VARCHAR |  | ศาสนา |
| admission_round_id | FK | INTEGER | `admission_round` | สมัครในรอบไหน |
| admission_course_plan_id | FK | INTEGER | `admission_course_plan` | สมัครแผนไหน |
| exam_room_id | FK | INTEGER | `exam_room` | นั่งสอบห้องไหน |
| seat_number |  | VARCHAR† |  | เลขที่นั่งสอบ |
| prev_school_name |  | VARCHAR |  | โรงเรียนเดิม |
| prev_school_province |  | VARCHAR |  | จังหวัดโรงเรียนเดิม |
| prev_degree |  | VARCHAR |  | วุฒิที่จบ |
| gpax |  | NUMERIC |  | เกรดเฉลี่ยสะสม |
| score_raw |  | NUMERIC |  | คะแนนสอบดิบ |
| status |  | VARCHAR |  | สถานะการสมัคร |
| fee_paid |  | BOOLEAN |  | จ่ายค่าสมัครแล้ว |
| fee_paid_at |  | TIMESTAMPTZ |  | เวลาที่จ่าย |
| payment_slip_url |  | VARCHAR |  | สลิปชำระเงิน |
| reserve_rank |  | INTEGER |  | ลำดับตัวสำรอง |
| documents_complete |  | BOOLEAN† |  | เอกสารครบไหม |
| extra_fields |  | JSONB |  | ช่องเพิ่มเติม (JSON) |
| last_edited_at |  | TIMESTAMPTZ |  | เวลาแก้ล่าสุด |
| applied_at |  | TIMESTAMPTZ |  | เวลาที่ยื่นสมัคร |
| status_changed_at |  | TIMESTAMPTZ |  | เวลาเปลี่ยนสถานะ |
| last_edited_by | FK | INTEGER | `app_user` | ผู้แก้ล่าสุด |
| fee_verified_by | FK | INTEGER | `app_user` | ผู้ตรวจสลิป |

#### 4. applicant_address

ที่อยู่ผู้สมัคร ตามทะเบียนบ้านและปัจจุบัน

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| applicant_address_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสที่อยู่ |
| application_id | FK | INTEGER | `application` | เป็นของใบสมัครใบไหน |
| address_type |  | VARCHAR |  | ตามทะเบียน/ปัจจุบัน |
| house_code |  | VARCHAR |  | รหัสทะเบียนบ้าน |
| house_no |  | VARCHAR |  | บ้านเลขที่ |
| moo |  | VARCHAR |  | หมู่ |
| soi |  | VARCHAR |  | ซอย |
| street |  | VARCHAR |  | ถนน |
| sub_district_id | FK | INTEGER | `sub_district` | ตำบล/แขวง (อำเภอ จังหวัด รหัสไปรษณีย์ ดูจาก sub_district) |
| phone_number |  | VARCHAR |  | เบอร์โทรของที่อยู่นี้ |

#### 5. applicant_guardian

บิดา มารดา ผู้ปกครองของผู้สมัคร ช่องทางติดต่อ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| applicant_guardian_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสผู้ปกครอง |
| application_id | FK | INTEGER | `application` | เป็นของใบสมัครใบไหน |
| role |  | VARCHAR |  | บิดา/มารดา/ผู้ปกครอง |
| relationship |  | VARCHAR |  | ความสัมพันธ์ |
| citizen_id |  | VARCHAR |  | เลขบัตรประชาชน |
| prefix |  | VARCHAR |  | คำนำหน้า |
| first_name_th |  | VARCHAR |  | ชื่อ |
| last_name_th |  | VARCHAR |  | นามสกุล |
| first_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR |  | นามสกุล (อังกฤษ) |
| dob |  | DATE |  | วันเกิด |
| gender |  | VARCHAR |  | เพศ |
| email |  | VARCHAR |  | อีเมล |
| phone_number |  | VARCHAR |  | เบอร์โทร |
| ethnicity |  | VARCHAR |  | เชื้อชาติ |
| nationality |  | VARCHAR |  | สัญชาติ |
| religion |  | VARCHAR |  | ศาสนา |
| occupation |  | VARCHAR |  | อาชีพ |
| workplace |  | VARCHAR |  | สถานที่ทำงาน |
| monthly_income |  | NUMERIC |  | รายได้ต่อเดือน |
| address_same_as |  | VARCHAR |  | ที่อยู่เดียวกับใคร |
| is_primary_contact |  | BOOLEAN |  | ผู้ติดต่อหลัก |

#### 6. applicant_health

ข้อมูลสุขภาพของผู้สมัคร 1 แถวต่อใบสมัคร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| applicant_health_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสข้อมูลสุขภาพ |
| application_id | FK | INTEGER | `application` | เป็นของใบสมัครใบไหน |
| blood_type |  | VARCHAR |  | หมู่เลือด |
| weight |  | NUMERIC |  | น้ำหนัก (กก.) |
| height |  | NUMERIC |  | ส่วนสูง (ซม.) |
| chronic_disease |  | TEXT |  | โรคประจำตัว |
| drug_allergy |  | TEXT |  | แพ้ยา |
| food_allergy |  | TEXT |  | แพ้อาหาร |

#### 7. application_document

เอกสารแนบใบสมัคร และผลตรวจของเจ้าหน้าที่

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| application_document_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสเอกสาร |
| application_id | FK | INTEGER | `application` | เป็นของใบสมัครใบไหน |
| field_definition_id | FK | INTEGER | `field_definition` | ชนิดเอกสาร (field_definition) |
| file_path |  | VARCHAR |  | ที่เก็บไฟล์ |
| file_name |  | VARCHAR |  | ชื่อไฟล์ |
| mime_type |  | VARCHAR |  | ชนิดไฟล์ |
| file_size |  | INTEGER |  | ขนาดไฟล์ |
| uploaded_at |  | TIMESTAMPTZ |  | เวลาที่อัปโหลด |
| verify_status |  | VARCHAR |  | ผลตรวจเอกสาร |
| verified_by | FK | INTEGER | `app_user` | ผู้ตรวจ |
| verified_at |  | TIMESTAMPTZ |  | เวลาที่ตรวจ |
| reject_reason |  | TEXT |  | เหตุผลที่ไม่ผ่าน |

#### 8. application_status_history

ประวัติการเปลี่ยนสถานะ ใช้ย้อนกลับรายการ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| application_status_history_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสประวัติ |
| application_id | FK | INTEGER | `application` | เป็นของใบสมัครใบไหน |
| from_status |  | VARCHAR |  | สถานะเดิม |
| to_status |  | VARCHAR |  | สถานะใหม่ |
| changed_by | FK | INTEGER | `app_user` | ผู้เปลี่ยน |
| changed_at |  | TIMESTAMPTZ |  | เวลาที่เปลี่ยน |
| note |  | TEXT |  | หมายเหตุ |

#### 9. exam_room

ห้องสอบของแต่ละรอบ ชี้ไปห้องกายภาพที่ใช้สอบ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| exam_room_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสห้องสอบ |
| admission_round_id | FK | INTEGER | `admission_round` | ใช้สอบในรอบไหน |
| school_room_id | FK | INTEGER | `school_room` | ห้องจริงที่ใช้สอบ |
| name |  | VARCHAR† |  | ชื่อห้องสอบ |
| capacity |  | INTEGER† |  | ที่นั่งสอบ |

### ตารางงานทะเบียนนักเรียนและการตั้งค่าทะเบียน

#### 10. student

นักเรียนที่มอบตัวแล้ว ข้อมูลตัวบุคคล สถานะ การจำหน่ายออก

ทีมอื่นอ้างตารางนี้ — ทีม A: `activity_result`, `attendance_record`, `grade_change_log`, `review_note`, `student_enrollment`, `student_score`, `student_subject_result`, `student_trait_score` · ทีม C: `assessment_assignment`, `behavior_entry`, `consent_record`, `data_access_log`, `generation_job_item`, `home_visit`, `screening`, `student_card`, `student_watch`, `support_case`, `trait_evaluation`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสภายในระบบ |
| student_code | UK | VARCHAR |  | รหัสนักเรียน |
| citizen_id | UK | VARCHAR |  | เลขบัตรประชาชน |
| prefix |  | VARCHAR |  | คำนำหน้า |
| first_name_th |  | VARCHAR |  | ชื่อ |
| last_name_th |  | VARCHAR |  | นามสกุล |
| first_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR |  | นามสกุล (อังกฤษ) |
| dob |  | DATE |  | วันเกิด |
| gender |  | VARCHAR |  | เพศ |
| email |  | VARCHAR |  | อีเมล |
| phone_number |  | VARCHAR |  | เบอร์โทร |
| ethnicity |  | VARCHAR |  | เชื้อชาติ |
| nationality |  | VARCHAR |  | สัญชาติ |
| religion |  | VARCHAR |  | ศาสนา |
| from_application_id | FK | INTEGER | `application` | มาจากใบสมัครใบไหน |
| entry_date |  | DATE |  | วันที่เข้าเรียน |
| graduation_date |  | DATE |  | วันที่จบการศึกษา |
| status |  | VARCHAR |  | สถานะนักเรียน (5 ค่า) |
| status_changed_at |  | TIMESTAMPTZ |  | เวลาเปลี่ยนสถานะ |
| status_effective_date |  | DATE |  | วันที่สถานะมีผล |
| destination_school |  | VARCHAR |  | สถานศึกษาปลายทาง |
| status_note |  | TEXT |  | เหตุผลจำหน่ายออก |
| prev_school_name |  | VARCHAR |  | สถานศึกษาเดิม |
| transfer_in_note |  | TEXT |  | หมายเหตุรับย้าย |
| last_edited_by | FK | INTEGER | `app_user` | ผู้แก้ล่าสุด |
| last_edited_at |  | TIMESTAMPTZ |  | เวลาแก้ล่าสุด |
| prev_school_province |  | VARCHAR |  | จังหวัดโรงเรียนเดิม |
| prev_degree |  | VARCHAR |  | วุฒิที่จบ |
| gpax |  | NUMERIC |  | เกรดเฉลี่ยสะสม |
| extra_fields |  | JSONB |  | ช่องเพิ่มเติม (JSON) |

ข้อบังคับ
- `status` CHECK IN (`studying`, `suspended`, `transferred`, `resigned`, `graduated`) · นับว่ากำลังศึกษาคือ `studying`
- ไม่ลบแถวนักเรียน เปลี่ยน `status` แทน

#### 11. student_address

ที่อยู่นักเรียน คัดลอกจากใบสมัครตอนมอบตัว

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_address_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสที่อยู่ |
| student_id | FK | INTEGER | `student` | เป็นของนักเรียนคนไหน |
| address_type |  | VARCHAR |  | ตามทะเบียน/ปัจจุบัน |
| house_code |  | VARCHAR |  | รหัสทะเบียนบ้าน |
| house_no |  | VARCHAR |  | บ้านเลขที่ |
| moo |  | VARCHAR |  | หมู่ |
| soi |  | VARCHAR |  | ซอย |
| street |  | VARCHAR |  | ถนน |
| sub_district_id | FK | INTEGER | `sub_district` | ตำบล/แขวง (อำเภอ จังหวัด รหัสไปรษณีย์ ดูจาก sub_district) |
| phone_number |  | VARCHAR |  | เบอร์โทรของที่อยู่นี้ |

#### 12. student_health

สุขภาพนักเรียน คัดลอกจากใบสมัครตอนมอบตัว

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_health_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสข้อมูลสุขภาพ |
| student_id | FK | INTEGER | `student` | เป็นของนักเรียนคนไหน |
| blood_type |  | VARCHAR |  | หมู่เลือด |
| weight |  | NUMERIC |  | น้ำหนัก (กก.) |
| height |  | NUMERIC |  | ส่วนสูง (ซม.) |
| chronic_disease |  | TEXT |  | โรคประจำตัว |
| drug_allergy |  | TEXT |  | แพ้ยา |
| food_allergy |  | TEXT |  | แพ้อาหาร |

#### 13. student_guardian

ผู้ปกครองของนักเรียน คัดลอกจากใบสมัคร ไม่มีตารางคั่น

ทีมอื่นอ้างตารางนี้ — ทีม C: `consent_record`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_guardian_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสผู้ปกครอง |
| student_id | FK | INTEGER | `student` | เป็นของนักเรียนคนไหน |
| role |  | VARCHAR |  | บิดา/มารดา/ผู้ปกครอง |
| relationship |  | VARCHAR |  | ความสัมพันธ์ |
| citizen_id |  | VARCHAR |  | เลขบัตรประชาชน |
| prefix |  | VARCHAR |  | คำนำหน้า |
| first_name_th |  | VARCHAR |  | ชื่อ |
| last_name_th |  | VARCHAR |  | นามสกุล |
| first_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR |  | นามสกุล (อังกฤษ) |
| dob |  | DATE |  | วันเกิด |
| gender |  | VARCHAR |  | เพศ |
| email |  | VARCHAR |  | อีเมล |
| phone_number |  | VARCHAR |  | เบอร์โทร |
| ethnicity |  | VARCHAR |  | เชื้อชาติ |
| nationality |  | VARCHAR |  | สัญชาติ |
| religion |  | VARCHAR |  | ศาสนา |
| occupation |  | VARCHAR |  | อาชีพ |
| workplace |  | VARCHAR |  | สถานที่ทำงาน |
| monthly_income |  | NUMERIC |  | รายได้ต่อเดือน |
| address_same_as |  | VARCHAR |  | ที่อยู่เดียวกับใคร |
| is_primary_contact |  | BOOLEAN |  | ผู้ติดต่อหลัก |

ข้อบังคับ
- partial unique index `(student_id) WHERE is_primary_contact` · นักเรียน 1 คนมีผู้ติดต่อหลักคนเดียว (C-1)

#### 14. student_document

เอกสารของนักเรียน คัดลอกจากเอกสารใบสมัครตอนมอบตัว

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_document_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสเอกสาร |
| student_id | FK | INTEGER | `student` | เป็นของนักเรียนคนไหน |
| field_definition_id | FK | INTEGER | `field_definition` | ชนิดเอกสาร (field_definition) |
| file_path |  | VARCHAR |  | ที่เก็บไฟล์ |
| file_name |  | VARCHAR |  | ชื่อไฟล์ |
| mime_type |  | VARCHAR |  | ชนิดไฟล์ |
| file_size |  | INTEGER |  | ขนาดไฟล์ |
| uploaded_at |  | TIMESTAMPTZ |  | เวลาที่อัปโหลด |
| verify_status |  | VARCHAR |  | ผลตรวจเอกสาร |
| verified_by | FK | INTEGER | `app_user` | ผู้ตรวจ |
| verified_at |  | TIMESTAMPTZ |  | เวลาที่ตรวจ |
| reject_reason |  | TEXT |  | เหตุผลที่ไม่ผ่าน |

#### 15. student_status_history

ประวัติการเปลี่ยนสถานะนักเรียน ใช้ย้อนกลับรายการ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_status_history_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสประวัติ |
| student_id | FK | INTEGER | `student` | เป็นของนักเรียนคนไหน |
| from_status |  | VARCHAR |  | สถานะเดิม |
| to_status |  | VARCHAR |  | สถานะใหม่ |
| changed_by | FK | INTEGER | `app_user` | ผู้เปลี่ยน |
| changed_at |  | TIMESTAMPTZ |  | เวลาที่เปลี่ยน |
| note |  | TEXT |  | หมายเหตุ |

#### 16. student_class_history

ประวัติห้องของนักเรียน เริ่ม-สิ้นสุด เลขที่

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_class_history_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสประวัติห้อง |
| student_id | FK | INTEGER | `student` | นักเรียนคนไหน |
| classroom_id | FK | INTEGER | `classroom` | อยู่ห้องเรียนไหน |
| class_no |  | INTEGER |  | เลขที่ในห้อง |
| start_date |  | DATE |  | เริ่มอยู่ห้องนี้ |
| end_date |  | DATE |  | ออกจากห้องนี้ |

ข้อบังคับ
- ไม่ลบแถวเก่าของนักเรียนที่ย้ายออกหรือจบ (ผลการเรียนย้อนหลังของทีม A อ้างถึง)

#### 17. classroom

ห้องเรียนต่อปีการศึกษา ระดับชั้น เลขห้อง

ทีมอื่นอ้างตารางนี้ — ทีม A: `class_subject`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| classroom_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสห้องเรียน |
| academic_year | FK | INTEGER | `academic_year` | ปีการศึกษา |
| education_level_id | FK | INTEGER | `education_level` | ระดับชั้น |
| room_no |  | INTEGER |  | เลขห้อง |
| study_program_id | FK | INTEGER | `study_program` | แผนการเรียน (ห้ามว่าง) |
| capacity |  | INTEGER |  | ความจุห้อง |
| school_room_id | FK | INTEGER | `school_room` | ใช้ห้องกายภาพไหน |
| display_name |  | VARCHAR NULL |  | ชื่อพิเศษ เช่น ห้อง EP |

ข้อบังคับ
- UK `(academic_year, education_level_id, room_no)` · ห้องเดียวกันห้ามซ้ำในปีเดียวกัน
- `study_program_id` NOT NULL (ทุกห้องต้องมีแผนการเรียน)
- `display_name` ว่าง = ใช้ชื่อปกติ เช่น ม.2/1

#### 18. classroom_homeroom_teacher

ครูประจำชั้นของห้อง ห้องหนึ่งหลายครู ครู 1 ห้องต่อปี

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| classroom_homeroom_teacher_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| classroom_id | FK | INTEGER | `classroom` | ห้องเรียนไหน |
| employee_id | FK | INTEGER | `employee` | ครูคนไหน |
| academic_year | FK | INTEGER | `academic_year` | ปีการศึกษา |
| updated_at 🆕 |  | TIMESTAMPTZ |  | แก้ไขล่าสุด ให้ทีม C รู้ว่าเปลี่ยนครูกลางปี (G-2) |

ข้อบังคับ
- UK `(employee_id, academic_year)` · ครู 1 คนเป็นครูประจำชั้นได้ 1 ห้องต่อปี (เหตุผลที่คง `academic_year` ไว้ · R-24)

### ตารางการตั้งค่าโรงเรียนและตารางที่เกี่ยวข้อ

#### 19. school_data

ข้อมูลโรงเรียน (โรงเรียนเดียว มีแถวเดียว) · ตัดรหัส สพฐ.

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| school_data_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสโรงเรียน |
| school_name_th |  | VARCHAR |  | ชื่อโรงเรียน (ไทย) |
| school_name_en |  | VARCHAR |  | ชื่อโรงเรียน (อังกฤษ) |
| house_no |  | VARCHAR |  | บ้านเลขที่ |
| moo |  | VARCHAR |  | หมู่ที่ |
| soi |  | VARCHAR |  | ซอย |
| street |  | VARCHAR |  | ถนน |
| sub_district_id | FK | INTEGER | `sub_district` | ตำบล/แขวง |
| logo_file_path 🆕 |  | VARCHAR NULL† |  | ที่เก็บไฟล์ตราโรงเรียน (S-5) |

#### 20. education_stage

ช่วงชั้น เช่น มัธยมต้น มัธยมปลาย ใช้ร่วมระดับชั้นและแผนการเรียน

ทีมอื่นอ้างตารางนี้ — ทีม A: `curriculum`, `grading_policy`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| education_stage_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสช่วงชั้น |
| stage_code | UK | VARCHAR |  | รหัสย่อ เช่น LOWER_SECONDARY |
| stage_name_th |  | VARCHAR |  | ชื่อไทย เช่น มัธยมต้น |
| stage_name_en |  | VARCHAR |  | ชื่ออังกฤษ |
| display_order |  | INTEGER |  | ลำดับแสดง |
| is_active |  | BOOLEAN |  | เปิดรับช่วงชั้นนี้ไหม |

#### 21. education_level

ระดับชั้นแถวละชั้น (ม.1–ม.6 อนาคตประถม) ใช้ร่วมสองฝั่ง · เลื่อนชั้นผ่านชั้นถัดไป

ทีมอื่นอ้างตารางนี้ — ทีม A: `locked_activity`, `study_plan`, `subject_grade_level`, `time_structure_grade_level`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| education_level_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสระดับชั้น |
| level_code | UK | VARCHAR |  | รหัสย่อ |
| level_name_th |  | VARCHAR |  | ชื่อไทย เช่น ม.1 |
| level_name_en |  | VARCHAR |  | ชื่ออังกฤษ |
| education_stage_id | FK | INTEGER | `education_stage` | ช่วงชั้นของระดับนี้ |
| next_education_level_id | FK | INTEGER | `education_level` | ชั้นถัดไป ว่าง=จบ |

#### 22. academic_year

ปีการศึกษา ใช้ร่วมสองฝั่ง · โรงเรียนเดียว ไม่มี schoolID

ทีมอื่นอ้างตารางนี้ — ทีม A: `curriculum`, `grading_policy` · ทีม C: `consent_record`, `rule_set_version`, `student_card`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| academic_year | PK | INTEGER |  | ปี พ.ศ. (2569) |
| is_active |  | BOOLEAN |  | ใช้งานอยู่ |

#### 23. semester

ภาคเรียนของปีการศึกษา · ภาคที่ 1, 2 ห้ามซ้ำในปีเดียวกัน

ทีมอื่นอ้างตารางนี้ — ทีม A: `class_subject`, `semester_setting`, `teacher_unavailability`, `teaching_group`, `timetable_history`, `timetable_version` · ทีม C: `assessment_round`, `home_visit`, `home_visit_period`, `screening`, `trait_round`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| semester_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสภาคเรียน |
| academic_year | FK | INTEGER | `academic_year` | ปีการศึกษา |
| semester_no |  | INTEGER |  | ภาคที่ (1, 2) |
| start_date |  | DATE |  | วันเปิดภาค |
| end_date |  | DATE |  | วันปิดภาค |
| is_current |  | BOOLEAN NOT NULL DEFAULT false |  | ภาคปัจจุบัน (1 ภาค) |

ข้อบังคับ
- UK `(academic_year, semester_no)` · ภาคที่ห้ามซ้ำในปีเดียวกัน
- partial unique index `(is_current) WHERE is_current` · มีภาคปัจจุบันได้ภาคเดียว · ทีม B เป็นคนเปลี่ยนค่า

#### 24. school_schedule

เวลาเข้า-ออกโรงเรียนและวันเรียน แยกตามระดับชั้น แผนการเรียน รายภาค

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| school_schedule_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสชุดเวลาเรียน |
| semester_id | FK | INTEGER | `semester` | ภาคเรียน |
| education_level_id | FK | INTEGER | `education_level` | ระดับชั้น |
| study_program_id | FK | INTEGER NULL† | `study_program` | แผน (ว่าง = ทุกแผน) |
| class_start_time |  | TIME |  | เวลาเริ่มเรียน |
| class_end_time |  | TIME |  | เวลาเลิกเรียน |
| gate_open_time |  | TIME |  | เวลาเปิดประตู |
| absent_time |  | TIME |  | เวลานับขาด |
| late_after_minutes |  | INTEGER |  | สายหลังกี่นาที |
| early_leave_before_minutes |  | INTEGER |  | กลับก่อนกี่นาที |
| study_days |  | SMALLINT[]† |  | วันในสัปดาห์ (1–7) |

ข้อบังคับ
- UK `(semester_id, education_level_id, study_program_id)` · ห้ามซ้ำในภาคเดียวกัน
- 1 แถว = เวลาเข้า-ออกโรงเรียนและวันเรียนของ 1 ภาค × 1 ระดับชั้น × 1 แผนการเรียน · ใช้ตัดสินว่านักเรียนมาสาย ขาด หรือกลับก่อน (คนละเรื่องกับคาบเรียน `academic.period` ของทีม A)
- `study_days` = วันในสัปดาห์ที่มีเรียน 1 = จันทร์ … 7 = อาทิตย์ เช่น `{1,2,3,4,5}` (จ–ศ) · `{1,2,3,4,5,6}` (จ–ส ห้องพิเศษ) · วันหยุดรายวันที่ (นักขัตฤกษ์ วันสอบ) ดูที่ `school_calendar`
- `study_program_id` ว่าง = ค่าตั้งต้นของระดับชั้นนั้น ใช้กับทุกแผน · มีค่า = ใช้เฉพาะแผนนั้นแทนค่าตั้งต้น · แอดมินจึงตั้งแค่ ม.1–ม.6 แล้วเพิ่มแถวเฉพาะแผนที่ต่างออกไป
- UK `(semester_id, education_level_id, study_program_id)` ใช้ `NULLS NOT DISTINCT` (PostgreSQL 15+) กันแถวค่าตั้งต้นซ้ำ
- หาแถวของนักเรียน: ห้องเรียนปัจจุบัน → `education_level_id` + `study_program_id` ของห้อง → ถ้ามีแถวที่ตรงแผนใช้แถวนั้น ไม่มีใช้แถวที่ `study_program_id` ว่าง
- ทีม B เป็นเจ้าของวันเรียน ทีม A อ่านผ่าน Internal API

#### 25. school_calendar

ปฏิทินโรงเรียน: เหตุการณ์ในปีการศึกษา

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| school_calendar_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสเหตุการณ์ |
| academic_year | FK | INTEGER | `academic_year` | ปีการศึกษา (เก็บไว้ เพราะงานช่วงปิดภาคไม่อยู่ในภาคเรียนไหน) |
| event_name |  | VARCHAR |  | ชื่อเหตุการณ์ |
| event_start_date |  | DATE |  | วันเริ่ม |
| event_end_date |  | DATE |  | วันสิ้นสุด |
| event_type |  | VARCHAR |  | ประเภท (4 ค่า) |
| education_level_id | FK | INTEGER NULL | `education_level` | ระดับชั้น (ว่าง = ทุกชั้น) |

ข้อบังคับ
- `event_type` CHECK IN (`exam`, `activity`, `holiday`, `other`) · วันหยุดคือ `holiday`
- `education_level_id` ว่าง = เหตุการณ์ของทั้งโรงเรียน · มีค่า = เฉพาะระดับชั้นนั้น (เช่น ม.6 สอบ O-NET)

#### 26. study_program

แผนการเรียนในระดับการศึกษาหนึ่ง แถวเดียวถาวร

ทีมอื่นอ้างตารางนี้ — ทีม A: `study_plan`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| study_program_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสแผนการเรียน |
| name |  | VARCHAR |  | ชื่อแผนการเรียน |
| education_stage_id | FK | INTEGER | `education_stage` | ช่วงชั้นของแผน |
| is_active |  | BOOLEAN |  | เปิดใช้ไหม |
| note |  | TEXT |  | หมายเหตุ |

#### 27. school_room

ห้องกายภาพ ชื่อ อาคาร ชั้น ความจุ สเปกห้องสอบ

ทีมอื่นอ้างตารางนี้ — ทีม A: `room_unavailability`, `schedule_change_request`, `timetable_entry`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| school_room_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสห้อง |
| name |  | VARCHAR |  | ชื่อห้อง |
| building_id | FK | INTEGER | `building` | อยู่อาคารไหน |
| floor |  | INTEGER |  | ชั้น |
| capacity |  | INTEGER |  | ความจุที่นั่ง |
| exam_capacity |  | INTEGER |  | ที่นั่งสอบ |
| is_exam_room |  | BOOLEAN |  | ใช้จัดสอบได้ไหม |
| exam_rows |  | INTEGER |  | แถวที่นั่งสอบ |
| exam_cols |  | INTEGER |  | คอลัมน์ที่นั่งสอบ |
| room_code | UK | VARCHAR |  | รหัสห้อง ห้ามซ้ำ |
| short_name |  | VARCHAR |  | ชื่อย่อ |
| room_type |  | VARCHAR |  | ประเภทห้อง (6 ค่า) |
| max_classes |  | INTEGER NOT NULL DEFAULT 1 |  | ใช้พร้อมกันได้กี่ห้อง |
| is_active |  | BOOLEAN NOT NULL DEFAULT true |  | ยังใช้งานอยู่ |

ข้อบังคับ
- `room_type` CHECK IN (`regular`, `lab`, `computer`, `sport`, `art`, `music`)
- `max_classes` = จำนวนห้องเรียนที่ใช้ห้องนี้พร้อมกันได้

#### 28. building

อาคารของโรงเรียน ห้องกายภาพชี้มาที่นี่ จำนวนห้องนับจาก SchoolRoom

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| building_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสอาคาร |
| building_no | UK | VARCHAR |  | เลขอาคาร |
| name |  | VARCHAR |  | ชื่ออาคาร |
| floor_count |  | INTEGER |  | จำนวนชั้น |
| is_active |  | BOOLEAN |  | ใช้งานอยู่ไหม |

#### 29. country

ประเทศ (ข้อมูลอ้างอิงสำหรับที่อยู่)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| country_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสประเทศ |
| country_name_th |  | VARCHAR |  | ชื่อประเทศ (ไทย) |
| country_name_en |  | VARCHAR |  | ชื่อประเทศ (อังกฤษ) |

#### 30. province

จังหวัด

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| province_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสจังหวัด |
| country_id | FK | INTEGER | `country` | ประเทศที่สังกัด |
| province_name_th |  | VARCHAR |  | ชื่อ (ไทย) |
| province_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |

#### 31. district

อำเภอ/เขต

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| district_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสอำเภอ/เขต |
| province_id | FK | INTEGER | `province` | จังหวัดที่สังกัด |
| district_name_th |  | VARCHAR |  | ชื่อ (ไทย) |
| district_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |

#### 32. sub_district

ตำบล/แขวง

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| sub_district_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสตำบล/แขวง |
| district_id | FK | INTEGER | `district` | อำเภอที่สังกัด |
| sub_district_name_th |  | VARCHAR |  | ชื่อ (ไทย) |
| sub_district_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| zip_code |  | VARCHAR |  | รหัสไปรษณีย์ |

#### 33. field_definition

ตั้งค่าช่องในฟอร์ม (เปิด/ปิด · บังคับกรอก · ชื่อที่แสดง · ลำดับ) ไม่ใช่ตัวข้อมูลผู้สมัคร คำตอบเก็บในคอลัมน์ของ Application / Student ตาม fieldKey

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| field_definition_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสช่องข้อมูล |
| form_type |  | VARCHAR |  | ฟอร์มสมัคร/นักเรียน |
| section_key |  | VARCHAR |  | หมวดข้อมูล |
| group_name |  | VARCHAR |  | กลุ่มย่อย |
| field_key |  | VARCHAR |  | รหัสช่อง |
| label_th |  | VARCHAR |  | ชื่อช่อง (ไทย) |
| label_en |  | VARCHAR |  | ชื่อช่อง (อังกฤษ) |
| field_no |  | VARCHAR |  | เลขกำกับช่อง |
| is_required |  | BOOLEAN |  | บังคับกรอกไหม |
| is_header |  | BOOLEAN |  | เป็นหัวข้อกลุ่ม |
| display_order |  | INTEGER |  | ลำดับแสดง |
| is_active |  | BOOLEAN |  | เปิดใช้ไหม |

#### 34. student_column_setting

ตั้งว่าหน้ารายชื่อนักเรียนโชว์คอลัมน์ไหน ข้อมูลจริงอยู่ในตาราง Student

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| student_column_setting_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสคอลัมน์ |
| label_th |  | VARCHAR |  | ชื่อที่แสดง |
| field_key |  | VARCHAR |  | ฟิลด์ที่ดึงมาแสดง |
| is_visible |  | BOOLEAN |  | แสดงหรือซ่อน |
| is_primary |  | BOOLEAN |  | คอลัมน์หลัก |
| is_locked |  | BOOLEAN |  | คอลัมน์ระบบ ลบไม่ได้ |
| align |  | VARCHAR |  | การจัดชิด |
| display_order |  | INTEGER |  | ลำดับแสดง |

#### 35. email_template

แบบร่างอีเมลสำเร็จรูปสำหรับแจ้งผลผู้ปกครอง

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| template_key | PK | VARCHAR |  | รหัสแบบร่าง |
| label |  | VARCHAR |  | ชื่อแบบร่าง |
| subject |  | VARCHAR |  | หัวเรื่องอีเมล |
| body |  | TEXT |  | เนื้อหาอีเมล |

#### 36. system_setting

ค่าตั้งค่าระบบ เช่น รูปแบบรหัสนักเรียน

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| setting_key | PK | VARCHAR |  | ชื่อค่าตั้งค่า |
| value |  | TEXT |  | ค่าที่ตั้งไว้ |
| description |  | TEXT |  | คำอธิบาย |
| updated_at |  | TIMESTAMPTZ |  | แก้ไขล่าสุด |

#### 37. activity_log

ประวัติการทำรายการของเจ้าหน้าที่

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| activity_log_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| occurred_at |  | TIMESTAMPTZ |  | เวลาที่ทำ |
| action |  | VARCHAR |  | สิ่งที่ทำ |
| status |  | VARCHAR |  | ผลรายการ |
| user_name |  | VARCHAR |  | ผู้ทำรายการ |
| action_type |  | VARCHAR |  | ชนิดรายการ |
| target_type |  | VARCHAR |  | เป้าหมายชนิดไหน |
| target_id |  | VARCHAR |  | เป้าหมายตัวไหน |

### ตารางงานบุคลากร

#### 38. employee

ข้อมูลหลักของบุคลากร/ครู (ตารางแม่ของตารางบุคลากรทุกตาราง)

ทีมอื่นอ้างตารางนี้ — ทีม A: `class_subject_teacher`, `locked_activity_teacher`, `teacher_condition`, `teacher_learning_area`, `teacher_subject`, `teacher_unavailability`, `teaching_group`, `timetable_entry_teacher` · ทีม C: `support_case`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| employee_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสบุคลากร |
| title_th |  | VARCHAR |  | คำนำหน้าชื่อ (ไทย) |
| title_en |  | VARCHAR |  | คำนำหน้า (อังกฤษ) |
| first_name_th |  | VARCHAR |  | ชื่อ (ไทย) |
| last_name_th |  | VARCHAR |  | นามสกุล (ไทย) |
| first_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR |  | นามสกุล (อังกฤษ) |
| id_type |  | VARCHAR |  | ประเภทบัตร/พาสปอร์ต |
| id_number |  | VARCHAR |  | เลขบัตร/เลขพาสปอร์ต |
| dob |  | DATE |  | วันเกิด |
| gender |  | VARCHAR |  | เพศ: ชาย / หญิง |
| blood_group |  | VARCHAR |  | หมู่เลือด |
| nationality |  | VARCHAR |  | สัญชาติ |
| religion |  | VARCHAR |  | ศาสนา |
| phone_number |  | VARCHAR |  | เบอร์โทรศัพท์ |
| email |  | VARCHAR |  | อีเมล |
| role |  | VARCHAR |  | บทบาท: บุคลากร / ครู |
| is_completed |  | BOOLEAN |  | ข้อมุลที่กรอกมาครบไหม |

#### 39. education

ประวัติการศึกษาของบุคลากร (1 คนมีได้หลายแถว)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| education_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสประวัติการศึกษา |
| employee_id | FK | INTEGER | `employee` | บุคลากร |
| degree |  | VARCHAR |  | ระดับวุฒิการศึกษา |
| major |  | VARCHAR |  | สาขาวิชา/วิชาเอก |
| institution |  | VARCHAR |  | สถานศึกษา |
| graduate_year |  | INTEGER |  | ปีที่สำเร็จการศึกษา |
| gpa |  | NUMERIC |  | เกรดเฉลี่ยสะสม |

#### 40. royal_decoration

เครื่องราชอิสริยาภรณ์ที่บุคลากรได้รับ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| royal_decoration_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| employee_id | FK | INTEGER | `employee` | บุคลากรผู้ได้รับ |
| decoration_class |  | VARCHAR |  | ชั้นเครื่องราชฯ |
| date_received |  | DATE |  | วันที่ได้รับ |
| year_received |  | INTEGER |  | ปีที่ได้รับ |
| gazette_reference |  | VARCHAR |  | อ้างอิงราชกิจจาฯ |

#### 41. license

ใบอนุญาต/ใบประกอบวิชาชีพของบุคลากร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| license_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสใบอนุญาต |
| employee_id | FK | INTEGER | `employee` | บุคลากรผู้ถือ |
| license_type |  | VARCHAR |  | ประเภทใบอนุญาต |
| issue_date |  | DATE |  | วันที่ออก |
| expiry_date |  | DATE |  | วันที่หมดอายุ |

#### 42. toeic_score

ผลสอบ TOEIC ของบุคลากร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| toeic_score_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสผลสอบ |
| employee_id | FK | INTEGER | `employee` | บุคลากรผู้สอบ |
| score |  | INTEGER |  | คะแนนสอบ |
| expiry_date |  | DATE |  | วันที่คะแนนหมดอายุ |
| document |  | VARCHAR |  | ไฟล์หลักฐานผลสอบ |

#### 43. job_detail

ข้อมูลการทำงาน/ตำแหน่งของบุคลากร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| job_detail_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสข้อมูลทำงาน |
| employee_id | FK | INTEGER | `employee` | บุคลากร |
| position_id | FK | INTEGER | `position` | ตำแหน่ง |
| department_id | FK | INTEGER | `department` | ฝ่ายงานที่สังกัด |
| staff_type_id | FK | INTEGER | `staff_type` | ประเภทบุคลากร |
| start_date |  | DATE |  | วันเริ่มงาน |
| salary |  | NUMERIC |  | เงินเดือน |
| work_status |  | VARCHAR |  | ทำงานอยู่/ออกแล้ว |

ข้อบังคับ
- `department_id` = ฝ่ายงานที่สังกัด ไม่ใช่กลุ่มสาระ

#### 44. training

ประวัติการอบรม/ศึกษาดูงานของบุคลากร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| training_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสการอบรม |
| employee_id | FK | INTEGER | `employee` | บุคลากรผู้เข้าอบรม |
| training_name |  | VARCHAR |  | ชื่อหลักสูตร/โครงการ |
| training_type |  | VARCHAR |  | ประเภทการอบรม |
| organizer |  | VARCHAR |  | หน่วยงานผู้จัด |
| start_date |  | DATE |  | วันที่เริ่ม |
| end_date |  | DATE |  | วันที่สิ้นสุด |
| hour |  | INTEGER |  | จำนวนชั่วโมง |
| location |  | VARCHAR |  | สถานที่จัด |
| country |  | VARCHAR |  | ประเทศที่จัด |
| province |  | VARCHAR |  | จังหวัดที่จัด |
| cost |  | NUMERIC |  | ค่าใช้จ่าย |

#### 45. family_member

สมาชิกครอบครัวของบุคลากร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| family_member_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสสมาชิกครอบครัว |
| employee_id | FK | INTEGER | `employee` | บุคลากรเจ้าของ |
| title_th |  | VARCHAR |  | คำนำหน้าชื่อ (ไทย) |
| title_en |  | VARCHAR |  | คำนำหน้า (อังกฤษ) |
| first_name_th |  | VARCHAR |  | ชื่อ (ไทย) |
| last_name_th |  | VARCHAR |  | นามสกุล (ไทย) |
| first_name_en |  | VARCHAR |  | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR |  | นามสกุล (อังกฤษ) |
| phone_number |  | VARCHAR |  | เบอร์โทรศัพท์ |
| relationship |  | VARCHAR |  | ความสัมพันธ์ |
| dob |  | DATE |  | วันเกิด |
| marital_status |  | VARCHAR |  | สถานภาพสมรส |
| life_status |  | VARCHAR |  | สถานะการมีชีวิต |
| career |  | VARCHAR |  | อาชีพ |
| education_level |  | VARCHAR |  | วุฒิ (ข้อความ) |

#### 46. address

ที่อยู่บุคลากร (1 คนหลายที่อยู่ แยกประเภท) · ต้องมีตำบลหรือที่อยู่เต็มอย่างน้อยหนึ่งช่อง

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| address_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสที่อยู่ |
| employee_id | FK | INTEGER | `employee` | บุคลากรเจ้าของ |
| house_no |  | VARCHAR |  | บ้านเลขที่ |
| moo |  | VARCHAR |  | หมู่ที่ |
| soi |  | VARCHAR |  | ซอย |
| street |  | VARCHAR |  | ถนน |
| sub_district_id | FK | INTEGER | `sub_district` | ตำบล (ว่างได้) |
| country_id | FK | INTEGER | `country` | ประเทศของที่อยู่ |
| address_line |  | TEXT |  | ที่อยู่ต่างประเทศ |
| address_type |  | VARCHAR |  | ทะเบียนบ้าน/ปัจจุบัน |

### ตารางการตั้งค่างานบุคลากร

#### 47. staff_type

ประเภทบุคลากร เช่น ข้าราชการครู ครูอัตราจ้าง ผู้บริหาร เจ้าหน้าที่ (หน้า ตั้งค่า > บุคลากร)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| staff_type_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสประเภทบุคลากร |
| type_code | UK | VARCHAR |  | รหัสย่อ เช่น GOV HIRE MGT |
| name |  | VARCHAR |  | ชื่อประเภท |
| description |  | TEXT |  | คำอธิบาย |
| color |  | VARCHAR |  | สีที่ใช้แสดง |
| is_active |  | BOOLEAN |  | เปิดใช้ไหม |
| display_order |  | INTEGER |  | ลำดับแสดง |

#### 48. position

ตำแหน่ง เช่น ครูผู้ช่วย ครูชำนาญการ ผู้อำนวยการ

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| position_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสตำแหน่ง |
| position_code | UK | VARCHAR |  | รหัสย่อ เช่น T0 T1 DIR |
| name |  | VARCHAR |  | ชื่อตำแหน่ง |
| is_active |  | BOOLEAN |  | เปิดใช้ไหม |
| display_order |  | INTEGER |  | ลำดับแสดง |

#### 49. position_staff_type

ตำแหน่งหนึ่งอยู่ได้หลายประเภทบุคลากร

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| position_staff_type_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| position_id | FK | INTEGER | `position` | ตำแหน่งไหน |
| staff_type_id | FK | INTEGER | `staff_type` | ประเภทบุคลากรไหน |

ข้อบังคับ
- UK `(position_id, staff_type_id)` · คู่นี้ซ้ำไม่ได้

#### 50. department

ฝ่ายงานของโรงเรียน เช่น ฝ่ายทะเบียน ฝ่ายกิจการนักเรียน มีหัวหน้าได้ (ไม่บังคับ) · กลุ่มสาระใช้ academic.learning_area ของทีม A

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| department_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสฝ่ายงาน |
| department_code | UK | VARCHAR |  | รหัสย่อของฝ่ายงาน |
| name |  | VARCHAR |  | ชื่อฝ่ายงาน |
| description |  | TEXT |  | คำอธิบาย |
| color |  | VARCHAR |  | สีที่ใช้แสดง |
| head_employee_id | FK | INTEGER | `employee` | หัวหน้าฝ่ายงาน (ว่างได้) |
| is_active |  | BOOLEAN |  | เปิดใช้ไหม |
| display_order |  | INTEGER |  | ลำดับแสดง |

ข้อบังคับ
- เป็นฝ่ายงานของโรงเรียนเท่านั้น (ฝ่ายทะเบียน ฝ่ายกิจการนักเรียน ฯลฯ) · กลุ่มสาระการเรียนรู้อยู่ที่ `academic.learning_area` ของทีม A · ไม่มี FK ระหว่างสองตาราง

#### 51. staff_work_time

เวลาทำงานปกติของบุคลากร ทั้งโรงเรียนมีแถวเดียว (วันเวลาเข้าออกงาน)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| staff_work_time_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสตั้งค่า |
| work_start |  | TIME |  | เวลาเข้างาน |
| work_end |  | TIME |  | เวลาเลิกงาน |
| lunch_start |  | TIME |  | เริ่มพักเที่ยง |
| lunch_end |  | TIME |  | สิ้นสุดพักเที่ยง |
| ot_start |  | TIME |  | เริ่มนับโอที |
| late_after_minutes |  | INTEGER |  | สายหลังกี่นาที |
| early_out_before_minutes |  | INTEGER |  | กลับก่อนกี่นาที |
| workdays |  | VARCHAR |  | วันทำงาน เช่น mon,tue,wed,thu,fri |

#### 52. shift

กะพิเศษ เช่น เวรรถโรงเรียน เวรกลางคืน (กะที่เลยเที่ยงคืน เวลาสิ้นสุดน้อยกว่าเวลาเริ่ม)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| shift_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสกะ |
| name |  | VARCHAR |  | ชื่อกะ |
| start_time |  | TIME |  | เวลาเริ่ม |
| end_time |  | TIME |  | เวลาสิ้นสุด |

#### 53. app_user

ผู้ใช้งานระบบ 1 บุคลากรมีได้ 1 บัญชี ชื่อและตำแหน่งดึงจาก Employees

ทีมอื่นอ้างตารางนี้ — ทีม A: `activity_result`, `assessment_item`, `attendance_session`, `curriculum`, `grade_change_log`, `grade_submission`, `grading_policy`, `ms_waiver`, `notification`, `remedial_attempt`, `review_note`, `schedule_change_request`, `student_score`, `student_trait_score`, `teacher_unavailability`, `timetable_history`, `timetable_version`, `unlock_request` · ทีม C: `assessment_assignment`, `assessment_result`, `assessment_round`, `behavior_entry`, `case_activity`, `change_log`, `consent_record`, `data_access_log`, `file_object`, `generation_job`, `home_visit`, `home_visit_appointment`, `home_visit_period`, `notification`, `registry_correction_request`, `rule_set_version`, `screening_item_answer`, `student_card`, `student_watch`, `support_case`, `trait_evaluation`, `trait_round`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| user_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสผู้ใช้ |
| employee_id | UK | INTEGER |  | เป็นบัญชีของบุคลากรคนไหน |
| access_role |  | VARCHAR |  | ผู้อำนวยการ/รองผู้อำนวยการ/ผู้ดูแลระบบ/ครู |
| is_active |  | BOOLEAN |  | ใช้งานอยู่ไหม |
| student_id 🆕 | FK, UK | INTEGER NULL† | `student` | เป็นบัญชีของนักเรียนคนไหน (ว่าง = ไม่ใช่บัญชีนักเรียน) |

ข้อบังคับ
- บุคลากร 1 คนมีบัญชีได้ 1 บัญชี และอาจยังไม่มีบัญชี · ตารางที่อ้างตัวครูให้อ้าง `employee.employee_id`
- `employee_id` ว่างได้ · UK `(student_id)` นักเรียน 1 คนมี 1 บัญชี
- CHECK `num_nonnulls(employee_id, student_id) <= 1` † · บัญชีผู้ปกครองว่างทั้งสองช่อง ผูกกับนักเรียนผ่าน `parent_student_link`
- `access_role` มี 6 บทบาท: ผู้อำนวยการ · รองผู้อำนวยการ · ผู้ดูแลระบบ · ครู · นักเรียน · ผู้ปกครอง (A-6)
- นักเรียนสถานะ `studying` มีบัญชีทุกคน (A-1) · ผู้ปกครอง 1 คน 1 บัญชี จับคู่คนเดียวกันจาก `student_guardian.citizen_id` (A-2)

#### 54. permission

สิทธิ์การใช้งานแต่ละอย่าง (8 รายการ รวม academic_teach · academic_manage ที่ทีม A ขอ) · ตารางสิทธิ์ตามบทบาทเขียนอยู่ในโค้ด ไม่ได้อยู่ในฐานข้อมูล

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| permission_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสสิทธิ์ |
| permission_key | UK | VARCHAR |  | view_dashboard / edit_settings ฯลฯ |
| label_th |  | VARCHAR |  | ชื่อสิทธิ์ที่แสดง |

ข้อบังคับ
- ค่าในตาราง: สิทธิ์เดิม 6 รายการ + `academic_teach` (ครูผู้สอน) + `academic_manage` (ครูฝ่ายวิชาการ) · ทีมอื่นอ้างด้วย `permission_key` ไม่ใช่ `permission_id`
- เพิ่มอีก 18 รายการ `care.*` ของทีม C (A-7) · รายชื่อครบอยู่ภาคผนวก ก ของ `raw/erd/from-team-c/reply-to-team-b-2026-12-18.md`

#### 55. user_permission

สิทธิ์รายบุคคลของผู้ใช้ (1 แถว = ให้สิทธิ์ 1 อย่าง)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| user_permission_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| user_id | FK | INTEGER | `app_user` | ผู้ใช้คนไหน |
| permission_id | FK | INTEGER | `permission` | ได้สิทธิ์ไหน |

ข้อบังคับ
- UK `(user_id, permission_id)` · คู่นี้ซ้ำไม่ได้

#### 56. signatory

ผู้ลงนามในเอกสาร ชื่อและตำแหน่งที่พิมพ์ลงเอกสาร ผูกกับบุคลากรได้ (ว่าง = บุคคลภายนอก)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| signatory_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสผู้ลงนาม |
| employee_id | FK | INTEGER | `employee` | เป็นบุคลากรคนไหน (ว่างได้) |
| prefix |  | VARCHAR |  | คำนำหน้าที่พิมพ์ |
| name |  | VARCHAR |  | ชื่อที่พิมพ์ |
| position |  | VARCHAR |  | ตำแหน่งที่พิมพ์ |
| display_order |  | INTEGER |  | ลำดับ |
| is_active |  | BOOLEAN |  | ใช้งานอยู่ไหม |

ข้อบังคับ
- ใช้รายชื่อผู้ลงนามที่นี่ที่เดียวทั้ง ปพ.1–7 (S-1)

#### 57. doc_signatory

เอกสารชนิดไหนให้ใครลงนามได้ (หนึ่งชนิดมีได้หลายคน)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| doc_signatory_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| signatory_id | FK | INTEGER | `signatory` | ผู้ลงนามคนไหน |
| doc_type |  | VARCHAR |  | ชนิดเอกสาร |
| display_order 🆕 |  | INTEGER |  | ลำดับลายเซ็นของเอกสารชนิดนั้น (S-4) |

ข้อบังคับ
- UK `(doc_type, signatory_id)` · คู่นี้ซ้ำไม่ได้
- `doc_type` ของเอกสารที่ทีม C ทำใช้ `PP3` `PP4` `PP5` `PP6` `PP7` ตรงกับ `document_type.doc_type_code` (S-2)

### ตารางที่ตกลงกับทีม C 18 ธ.ค. 2569

#### 58. document_type

🆕 ประเภทเอกสาร ปพ. (ย้ายจากทีม C)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| doc_type_code | PK | VARCHAR(5) |  | `PP3`–`PP7` |
| name |  | VARCHAR(100) NOT NULL |  | ชื่อเอกสาร |
| scope_level |  | VARCHAR(20) NOT NULL |  | ขอบเขตเอกสาร: รายนักเรียน / รายห้อง / ทั้งรุ่น |
| requires_request |  | BOOLEAN NOT NULL |  | ต้องมีคำขอก่อน (ปพ.7) |
| return_to_requester |  | BOOLEAN NOT NULL |  | ส่งกลับให้ครูผู้ขอ |

ข้อบังคับ
- CHECK `scope_level IN ('student', 'classroom', 'cohort')`
- ตัด `signer_titles` แล้ว · ผู้ลงนามและลำดับดูจาก `doc_signatory` (S-4)

#### 59. document_layout_version

🆕 รูปแบบเอกสาร ปพ. ที่ผู้ดูแลระบบตั้งค่า (ย้ายจากทีม C)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| layout_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรูปแบบ |
| doc_type_code | FK | VARCHAR(5) NOT NULL | `document_type` | ประเภทเอกสาร |
| version_no |  | SMALLINT NOT NULL |  | เวอร์ชันของรูปแบบ |
| config |  | JSONB NOT NULL |  | ช่องที่ซ่อนและข้อความที่โรงเรียนกำหนด |
| created_by | FK | INTEGER NOT NULL | `app_user` | ผู้ตั้งค่า |
| created_at |  | TIMESTAMPTZ NOT NULL |  | เวลาบันทึก |

ข้อบังคับ
- UK `(doc_type_code, version_no)`
- trigger ห้ามแก้หรือลบแถว · แก้รูปแบบ = เพิ่มเวอร์ชันใหม่

#### 60. document_request

🆕 คำขอจัดทำ ปพ.7 (ย้ายจากทีม C)

ทีมอื่นอ้างตารางนี้ — ทีม C: `generation_job`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| request_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสคำขอ |
| doc_type_code | FK | VARCHAR(5) NOT NULL | `document_type` | ประเภทเอกสาร |
| student_id | FK | INTEGER NOT NULL | `student` | นักเรียน |
| requested_by | FK | INTEGER NOT NULL | `app_user` | ครูผู้ขอ |
| requested_at |  | TIMESTAMPTZ NOT NULL |  | เวลาขอ |
| status |  | VARCHAR(20) NOT NULL |  | รอรับคำขอ / รับแล้ว / จัดทำเสร็จ / ส่งกลับให้ครูแล้ว |
| handled_by | FK | INTEGER NULL | `app_user` | ผู้รับคำขอ |
| accepted_at |  | TIMESTAMPTZ NULL |  | เวลารับ |
| returned_at |  | TIMESTAMPTZ NULL |  | เวลาส่งกลับให้ครู |

ข้อบังคับ
- CHECK `status IN ('pending', 'accepted', 'completed', 'returned')`
- CHECK `status = 'pending' OR accepted_at IS NOT NULL`
- CHECK `status <> 'returned' OR returned_at IS NOT NULL`

#### 61. education_document

🆕 เอกสาร ปพ. 1 ฉบับ (ย้ายจากทีม C · ทีม C เขียนผ่าน API)

ทีมอื่นอ้างตารางนี้ — ทีม C: `generation_job_item`

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| document_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสฉบับ |
| doc_type_code | FK | VARCHAR(5) NOT NULL | `document_type` | ประเภทเอกสาร |
| academic_year | FK | INTEGER NOT NULL | `academic_year` | ปีการศึกษา |
| semester_id | FK | INTEGER NULL | `semester` | ภาคเรียน |
| student_id | FK | INTEGER NULL | `student` | นักเรียน (เมื่อ `scope_level = student`) |
| classroom_id | FK | INTEGER NULL | `classroom` | ห้อง (เมื่อ `scope_level = classroom`) |
| version_no |  | SMALLINT NOT NULL |  | ฉบับที่ของเอกสารขอบเขตเดียวกัน |
| doc_no |  | VARCHAR(30) NULL |  | เลขที่เอกสาร |
| layout_id | FK | INTEGER NULL | `document_layout_version` | รูปแบบที่ใช้ (ว่าง = รูปแบบมาตรฐาน) |
| file_id | UK | INTEGER NOT NULL |  | รหัสไฟล์ใน `care.file_object` ของทีม C · **ไม่ทำ FK** (P-3) |
| status |  | VARCHAR(20) NOT NULL |  | สถานะฉบับ |
| signatures |  | JSONB NULL |  | การลงนาม เรียงตาม `doc_signatory.display_order` · เก็บชื่อ ณ วันลงนาม และ `signatory_id` |
| delivered_at |  | TIMESTAMPTZ NULL |  | เวลาส่งมอบ |
| delivered_by | FK | INTEGER NULL | `app_user` | ผู้ส่งมอบ |

ข้อบังคับ
- CHECK `status IN ('printed', 'signed', 'delivered', 'superseded')`
- UK `(doc_type_code, academic_year, semester_id, student_id, classroom_id, version_no)` NULLS NOT DISTINCT
- UK `(doc_type_code, academic_year, semester_id, student_id, classroom_id)` NULLS NOT DISTINCT `WHERE status <> 'superseded'` · ฉบับปัจจุบันมีได้ 1 ฉบับต่อขอบเขต
- CHECK `status <> 'delivered' OR delivered_at IS NOT NULL`
- CHECK `status NOT IN ('signed', 'delivered') OR signatures IS NOT NULL`
- trigger: ปีของ `semester_id` และ `classroom_id` ต้องตรงกับ `academic_year` (H-4)
- trigger: ขอบเขตตรงกับ `document_type.scope_level` (`student` มีแค่ `student_id` · `classroom` มีแค่ `classroom_id` · `cohort` ว่างทั้งคู่) และ `layout_id` เป็นของ `doc_type_code` เดียวกัน
- ตัด `job_id` แล้ว · ทีม C ผูกจาก `generation_job_item` ฝั่งตัวเอง (P-2)

#### 62. grade_level_head

🆕 หัวหน้าระดับและรองหัวหน้าระดับ ต่อระดับชั้นต่อปีการศึกษา

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| grade_level_head_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| education_level_id | FK | INTEGER NOT NULL | `education_level` | ระดับชั้น |
| academic_year | FK | INTEGER NOT NULL | `academic_year` | ปีการศึกษา |
| employee_id | FK | INTEGER NOT NULL | `employee` | บุคลากรคนไหน |
| role |  | VARCHAR NOT NULL |  | หัวหน้า / รอง |

ข้อบังคับ
- CHECK `role IN ('head', 'deputy')`
- UK `(education_level_id, academic_year, role)` · หัวหน้า 1 รอง 1 ต่อระดับต่อปี
- UK `(education_level_id, academic_year, employee_id)`

#### 63. parent_student_link

🆕 ผูกบัญชีผู้ปกครองกับนักเรียน (ย้ายจากทีม C)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| link_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสการผูกบัญชี |
| user_id | FK | INTEGER NOT NULL | `app_user` | บัญชีผู้ปกครอง (เดิมทีม C ชื่อ `parent_id`) |
| student_id | FK | INTEGER NOT NULL | `student` | นักเรียน |
| linked_at |  | TIMESTAMPTZ NOT NULL |  | วันที่ผูก |

ข้อบังคับ
- UK `(user_id, student_id)` (C-1)
- ตัด `is_primary` แล้ว · ผู้ติดต่อหลักดู `student_guardian.is_primary_contact`

#### 64. registry_correction_request

🆕 กล่องขาเข้าของคำขอแก้ข้อมูลทะเบียน ทีม C สร้างผ่าน API (R-1)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| registry_correction_request_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสคำขอ |
| student_id | FK | INTEGER NOT NULL | `student` | นักเรียนที่ขอแก้ข้อมูล |
| field_key |  | VARCHAR(80) NOT NULL |  | คอลัมน์ที่ขอแก้ แบบ ตาราง.คอลัมน์ เช่น `student_guardian.phone_number` |
| old_value |  | TEXT NULL |  | ค่าเดิม |
| new_value |  | TEXT NOT NULL |  | ค่าที่ขอให้แก้ |
| requested_by | FK | INTEGER NOT NULL | `app_user` | ครูผู้ขอ |
| requested_at |  | TIMESTAMPTZ NOT NULL |  | เวลาขอ |
| result_item_id |  | INTEGER NULL |  | รหัสอ้างอิงฝั่งทีม C · **ไม่ทำ FK** |
| status |  | VARCHAR NOT NULL† |  | รอตรวจ / แก้แล้ว / ปฏิเสธ |
| handled_by | FK | INTEGER NULL† | `app_user` | เจ้าหน้าที่งานทะเบียนที่ตรวจ |
| handled_at |  | TIMESTAMPTZ NULL† |  | เวลาที่ตรวจ |

ข้อบังคับ
- CHECK `status IN ('pending', 'approved', 'rejected')` †
- รายการ `field_key` ที่ขอแก้ได้อยู่ภาคผนวก ง ของ `raw/erd/from-team-c/reply-to-team-b-2026-12-18.md` (R-3)
- คนละตารางกับคิวสำรองของทีม C ซึ่งทีม C จะเปลี่ยนชื่อ (C2-3)

#### 65. data_access_log

🆕 ประวัติการเปิดดูข้อมูลอ่อนไหวของทีม B (PDPA) รูปแบบเดียวกับ `care.data_access_log` (L-2)

| Column | Key | Type | อ้างถึง | Description |
| --- | --- | --- | --- | --- |
| access_id | PK | INTEGER GENERATED BY DEFAULT AS IDENTITY |  | รหัสรายการ |
| user_id | FK | INTEGER NOT NULL | `app_user` | ผู้เปิดดู |
| student_id | FK | INTEGER NOT NULL | `student` | นักเรียนเจ้าของข้อมูล |
| data_category |  | VARCHAR(20) NOT NULL |  | หมวดข้อมูลที่เปิด · ทีม B ยังไม่กำหนดรายการค่า จึงยังไม่มี CHECK |
| entity_id |  | INTEGER NULL |  | แถวที่เปิด (ว่าง = เปิดทั้งหมวด) |
| action |  | VARCHAR(20) NOT NULL |  | เปิดดู / ดาวน์โหลด |
| accessed_at |  | TIMESTAMPTZ NOT NULL |  | เวลาเปิด |

ข้อบังคับ
- CHECK `action IN ('view', 'download')`
- INDEX `(student_id, accessed_at)` · `(user_id, accessed_at)`
- บัญชีของแอปได้แค่ `INSERT` และ `SELECT` (ห้ามแก้หรือลบประวัติ)
