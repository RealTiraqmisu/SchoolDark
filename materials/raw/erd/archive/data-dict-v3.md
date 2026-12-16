# Data Dictionary ฉบับ ER v3 (ผังล่าสุด) · พร้อมจุดชนข้ามทีม A / C

> สร้างด้วยสคริปต์ `materials/tools/erd_v3_datadict.py` เมื่อ 2026-12-15 · **ห้ามแก้มือ** แก้ที่ผังแล้วรันสคริปต์ใหม่
> ที่มา: แท็บ "ER ทั้งระบบ (ต้นฉบับ · แก้ที่นี่ที่เดียว) v3" ใน `materials/wiki/erd-by-claude.drawio`
> ผังไม่มีชนิดข้อมูล · ช่อง Type ยืมจากเล่มโครงงาน 1 เมื่อจับคู่คอลัมน์ได้ · "—" = คอลัมน์ใหม่ที่เล่มยังไม่มี
> ช่อง "ทีมขอ" อ่านจากสีพื้นแถว (ฟ้าเขียว `#2DD4BF` = A · เหลือง `#FACC15` = C) · สถานะตารางอ่านจากสีหัวตาราง ตามคำอธิบายสีในผัง

**ทั้งหมด 57 ตาราง · 495 คอลัมน์** · merge แล้ว 17 ตาราง · ชนแต่ยังไม่ตกลง 5 ตาราง

## 1. จุดชนข้ามทีม

### 1.1 รายตาราง (จากป้ายดำเหนือตารางในผัง)

| ตาราง | สถานะ | ชนกับทีม | ป้ายในผัง |
|---|---|---|---|
| email_template | ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว) | C | ⚠️ ชน C: Notification · ยังไม่ได้ตกลงกับทีม C |
| activity_log | ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว) | C | ⚠️ ชน C: ChangeLog · ยังไม่ได้ตกลงกับทีม C |
| student_guardian | ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว) | C | ⚠️ ชน C: ParentStudentLink (ผู้ปกครอง · is_primary ซ้ำ) · ยังไม่ได้ตกลงกับทีม C |
| student_document | ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว) | C | ⚠️ ชน C: FileObject · ยังไม่ได้ตกลงกับทีม C |
| user_permission | ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว) | C | ⚠️ ชน C: บัญชีนักเรียน/ผู้ปกครอง (Q6) · ฝั่ง A ตกลงแล้ว (Q5) · ยังไม่ได้ตกลงกับทีม C |
| classroom_homeroom_teacher | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) · ⚠️ แต่ยังมีจุดชน | C (merge จาก A) | ✓ merge A ← homeroom_teacher · ใช้ตารางทีม B ⚠️ ชน C: TeacherResponsibility (ครูที่ปรึกษา × นักเรียน × ภาค) · ยังไม่ได้ตกลงกับทีม C |
| app_user | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) · ⚠️ แต่ยังมีจุดชน | C (merge จาก A) | ✓ merge A ← app_user · ใช้ตารางทีม B ⚠️ ชน C: app_user ของ C มีบัญชีนักเรียน/ผู้ปกครอง (Q6) · ยังไม่ได้ตกลงกับทีม C |
| employee | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← app_user (ชื่อครู) · ใช้ตารางทีม B |
| education_level | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← grade_level · ใช้ตารางทีม B |
| academic_year | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← academic_year · ใช้ตารางทีม B |
| job_detail | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← app_user (สังกัด สถานะ) · ใช้ตารางทีม B |
| semester | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← semester · ใช้ตารางทีม B |
| school_calendar | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← school_holiday · ใช้ตารางทีม B |
| school_room | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← room · ใช้ตารางทีม B |
| classroom | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← classroom · ใช้ตารางทีม B |
| student | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← student · ใช้ตารางทีม B |
| student_class_history | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← student_classroom · ใช้ตารางทีม B |
| education_stage | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← grade_level (ม.ต้น/ม.ปลาย) · ใช้ตารางทีม B |
| building | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← room · ใช้ตารางทีม B |
| position | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← role (ตำแหน่ง) · ใช้ตารางทีม B |
| department | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← app_user (สังกัด) · ใช้ตารางทีม B กลุ่มสาระใช้ learning_area ของ A (Q2 ตกลงแล้ว) |
| permission | merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B) | — (merge จาก A) | ✓ merge A ← role · user_role · ใช้ตารางทีม B |

### 1.2 คอลัมน์ที่เพิ่มหรือเปลี่ยนเพราะทีมอื่นขอ (แถวพื้นสีทีม)

| ตาราง | คอลัมน์ | Key | ทีมที่ขอ | Description |
|---|---|---|---|---|
| academic_year | academic_year | PK | A | ปี พ.ศ. (2569) |
| semester | is_current |  | A | ภาคปัจจุบัน (1 ภาค) |
| semester | (academic_year, semester_no) | UK | A | ภาคที่ห้ามซ้ำในปีเดียวกัน |
| school_calendar | education_level_id | FK | A | ระดับชั้น (ว่าง = ทุกชั้น) |
| school_room | room_code | UK | A | รหัสห้อง ห้ามซ้ำ |
| school_room | short_name |  | A | ชื่อย่อ |
| school_room | room_type |  | A | ประเภทห้อง (6 ค่า) |
| school_room | max_classes |  | A | ใช้พร้อมกันได้กี่ห้อง |
| school_room | is_active |  | A | ยังใช้งานอยู่ |
| classroom | display_name |  | A | ชื่อพิเศษ เช่น ห้อง EP |
| classroom | (academic_year, education_level_id, room_no) | UK | A | ห้องเดียวกันห้ามซ้ำในปีเดียวกัน |

### 1.3 โน้ตสำหรับคุยรวม DB (คัดจากกล่องโน้ตในผังตรงตัว)

> ที่มา: team-a-cross-team-change-summary.md (B1–B8 · Q1–Q10) · from-team-a/for-registry-team.md · คำตอบ wiki/erd/to-other-teams/reply-to-team-a-2026-12-13.md · อัปเดต 2026-12-13 (plan 370)
>
> ① ตกลงแล้ว · ทำในผังแล้ว
> • B1 academic_year ใช้ปี พ.ศ. เป็น PK (INTEGER) ✓
> • B2–B5 school_room เพิ่ม room_code (UK) · short_name · room_type 6 ค่า · max_classes · is_active ✓
> • B4 semester.is_current (มีได้ภาคเดียว) ✓ · semester UK คู่ (academic_year, semester_no) ✓
> • B6 / Q1 snake_case เอกพจน์ ✓ · schema registry / academic / care ✓
> • G1 / Q4 PostgreSQL ตัวเดียว แยก schema · FK ข้าม schema · ระบบเป็น SOA · ทีม A/C อ่านข้อมูลผ่าน Internal API ของทีม B (B8)
> • G2 PK ทุกตาราง INTEGER GENERATED BY DEFAULT AS IDENTITY · public_id เฉพาะลิงก์ส่งออกนอกระบบ
> • B7 ไม่ลบแถวเก่าใน student_class_history ✓
> • Q2 กลุ่มสาระใช้ academic.learning_area ของทีม A · department = ฝ่ายงาน ✓
> • Q3 ทุกห้องมี study_program_id (ห้ามว่าง) ✓ · Q5 permission เพิ่ม academic_teach · academic_manage ✓
> • Q7 student.status 5 ค่า · Q8 event_type 4 ค่า + school_calendar.education_level_id · Q9 classroom.display_name ✓
> • R-4 ตารางลา/บัตรสาย 6 ตาราง ย้ายไปแท็บ "พักไว้" (ไม่ทำแล้ว) · R-24 คง classroom_homeroom_teacher.academic_year
>
> ② ตารางที่ชนกัน ยังไม่ตกลง (ป้าย ⚠️ ในผัง)
> • C app_user · user_permission ↔ บัญชีนักเรียน / ผู้ปกครอง (Q6 · X-1)
> • C classroom_homeroom_teacher ↔ TeacherResponsibility (X-2)
> • C student_guardian ↔ ParentStudentLink (is_primary ซ้ำ · X-3)
> • C student_document ↔ FileObject · activity_log ↔ ChangeLog · email_template ↔ Notification (X-4–X-6)
>
> ③ รอคำตอบ / ยังต้องทำ
> • A รอทีม A ตอบ L-1–L-3 (teacher_learning_area อ้างครูด้วย employee_id) และ N-1–N-6 (สิทธิ์ DB · ON DELETE · claim ใน Token ฯลฯ)
> • B8 ทำ Internal API ให้ทีม A / C อ่านข้อมูล
> • Q10 (A กับ C) ผลคุณลักษณะฯ ส่งรายภาคหรือรายข้อ
> • ชนิดข้อมูล · CHECK · UK คู่ อยู่ใน wiki/erd/to-other-teams/data-dict-registry-v3.md (ผังนี้ไม่มีช่องชนิดข้อมูล)
>
> ④ ยังไม่อยู่ในผัง
> • C TeacherResponsibility · ParentStudentLink · RegistryCorrectionRequest — จะวาดหรือเขียนหมายเหตุ ยังไม่ตัดสิน
> • A ไม่ต้องวาด: learning_area · teacher_learning_area · teacher_subject · semester_setting (3 deadline) อยู่ schema academic
> • เอกสารอื่น (erd-spec · CONTEXT · เล่ม Word) ยังใช้ชื่อเก่า camelCase · ชื่อในผังนี้คือฉบับล่าสุด
>

## 2. ต่างจากเล่มโครงงาน 1 ตรงไหน

- ตารางที่มีใน v3 แต่เล่มไม่มี (1): `exam_room`
- ตารางที่มีในเล่มแต่ v3 ไม่มี (0): —
- เปลี่ยนชื่อมากกว่าแปลง snake_case (11): `EducationLevels` → `education_level`, `AcademicYears` → `academic_year`, `Semesters` → `semester`, `Countries` → `country`, `Provinces` → `province`, `Districts` → `district`, `SubDistricts` → `sub_district`, `Employees` → `employee`, `RoyalDecorations` → `royal_decoration`, `JobDetails` → `job_detail`, `User` → `app_user`

| ตาราง | คอลัมน์ใหม่ใน v3 | คอลัมน์ในเล่มที่ v3 ไม่มี |
|---|---|---|
| academic_year | — | academicYearID |
| semester | is_current, (academic_year, semester_no) | — |
| school_schedule | education_level_id, study_program_id, (semester_id, education_level_id, study_program_id) | — |
| school_calendar | education_level_id | — |
| school_room | room_code, short_name, room_type, max_classes, is_active | — |
| classroom | display_name, (academic_year, education_level_id, room_no) | — |
| application | exam_room_id, seat_number, documents_complete | — |

- ชื่อคอลัมน์ที่ยังเป็น camelCase ในผัง v3 (0): —
- กล่อง "(เดิม)" ที่เก็บไว้ดูเทียบ ไม่นับเป็นตาราง: (เดิม) AcademicYears, (เดิม) Semesters, (เดิม) SchoolRoom

## 3. พจนานุกรมข้อมูล

### ตารางงานรับสมัครนักเรียน (9)

#### 1. admission_round

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: รอบรับสมัครของแต่ละปีการศึกษา ปีหนึ่งมีได้หลายรอบ เช่น สอบรอบห้องพิเศษ (SMIP, SMT, CHIP, etc.) และสอบรอบห้องธรรมดา · กำหนดการทั้ง 6 วันอยู่ที่รอบ (เปิดคนละวันให้เปิดเป็นรอบใหม่)
- ในเล่มโครงงาน 1: `AdmissionRound`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| admission_round_id | PK | SERIAL | รหัสรอบรับสมัคร |  |
| academic_year | FK | INTEGER | ปีการศึกษา |  |
| name |  | VARCHAR | ชื่อรอบ |  |
| apply_start |  | DATE | วันเปิดรับสมัคร |  |
| apply_end |  | DATE | วันปิดรับสมัคร |  |
| exam_date |  | DATE | วันสอบ |  |
| announce_date |  | DATE | วันประกาศผล |  |
| report_date |  | DATE | วันรายงานตัว |  |
| enroll_date |  | DATE | วันมอบตัว |  |
| is_open |  | BOOLEAN | เปิดรับอยู่ไหม |  |
| created_at |  | TIMESTAMP | วันที่สร้าง |  |

#### 2. admission_course_plan

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: แผนการเรียนที่เปิดรับต่อรอบ เก็บจำนวนที่รับ ระเบียบ และค่าสมัครของแต่ละแผน (ค่าสมัครต่างกันได้แม้สอบรอบเดียวกัน)
- ในเล่มโครงงาน 1: `AdmissionCoursePlan`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| admission_course_plan_id | PK | SERIAL | รหัสแผนการเรียน |  |
| admission_round_id | FK | INTEGER | อยู่ในรอบรับสมัครไหน |  |
| study_program_id | FK | INTEGER | แผนการเรียนไหน |  |
| capacity |  | INTEGER | จำนวนที่รับ |  |
| regulations |  | TEXT | ระเบียบการรับสมัคร |  |
| fee_amount |  | NUMERIC | ค่าสมัคร |  |

#### 3. application

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ใบสมัครแต่ละใบ เป็น log ข้อมูล ณ วันยื่น ติดตามสถานะ
- ในเล่มโครงงาน 1: `Application`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| application_id | PK | SERIAL | รหัสใบสมัคร |  |
| applicant_code | UK | VARCHAR | รหัสผู้สมัคร |  |
| citizen_id |  | VARCHAR | รหัสบัตรประชาชน |  |
| prefix |  | VARCHAR | คำนำหน้า |  |
| first_name_th |  | VARCHAR | ชื่อ |  |
| last_name_th |  | VARCHAR | นามสกุล |  |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |  |
| dob |  | DATE | วันเกิด |  |
| gender |  | VARCHAR | เพศ |  |
| email |  | VARCHAR | อีเมลผู้สมัคร |  |
| phone_number |  | VARCHAR | เบอร์ผู้สมัคร |  |
| ethnicity |  | VARCHAR | เชื้อชาติ |  |
| nationality |  | VARCHAR | สัญชาติ |  |
| religion |  | VARCHAR | ศาสนา |  |
| admission_round_id | FK | INTEGER | สมัครในรอบไหน |  |
| admission_course_plan_id | FK | INTEGER | สมัครแผนไหน |  |
| exam_room_id | FK | — | นั่งสอบห้องไหน |  |
| seat_number |  | — | เลขที่นั่งสอบ |  |
| prev_school_name |  | VARCHAR | โรงเรียนเดิม |  |
| prev_school_province |  | VARCHAR | จังหวัดโรงเรียนเดิม |  |
| prev_degree |  | VARCHAR | วุฒิที่จบ |  |
| gpax |  | NUMERIC | เกรดเฉลี่ยสะสม |  |
| score_raw |  | NUMERIC | คะแนนสอบดิบ |  |
| status |  | VARCHAR | สถานะการสมัคร |  |
| fee_paid |  | BOOLEAN | จ่ายค่าสมัครแล้ว |  |
| fee_paid_at |  | TIMESTAMP | เวลาที่จ่าย |  |
| payment_slip_url |  | VARCHAR | สลิปชำระเงิน |  |
| reserve_rank |  | INTEGER | ลำดับตัวสำรอง |  |
| documents_complete |  | — | เอกสารครบไหม |  |
| extra_fields |  | JSONB | ช่องเพิ่มเติม (JSON) |  |
| last_edited_at |  | TIMESTAMP | เวลาแก้ล่าสุด |  |
| applied_at |  | TIMESTAMP | เวลาที่ยื่นสมัคร |  |
| status_changed_at |  | TIMESTAMP | เวลาเปลี่ยนสถานะ |  |
| last_edited_by | FK | VARCHAR | ผู้แก้ล่าสุด |  |
| fee_verified_by | FK | VARCHAR | ผู้ตรวจสลิป |  |

#### 4. applicant_address

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ที่อยู่ผู้สมัคร ตามทะเบียนบ้านและปัจจุบัน
- ในเล่มโครงงาน 1: `ApplicantAddress`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| applicant_address_id | PK | SERIAL | รหัสที่อยู่ |  |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |  |
| address_type |  | VARCHAR | ตามทะเบียน/ปัจจุบัน |  |
| house_code |  | VARCHAR | รหัสทะเบียนบ้าน |  |
| house_no |  | VARCHAR | บ้านเลขที่ |  |
| moo |  | VARCHAR | หมู่ |  |
| soi |  | VARCHAR | ซอย |  |
| street |  | VARCHAR | ถนน |  |
| sub_district_id | FK | INTEGER | ตำบล/แขวง (อำเภอ จังหวัด รหัสไปรษณีย์ ดูจาก sub_district) |  |
| phone_number |  | VARCHAR | เบอร์โทรของที่อยู่นี้ |  |

#### 5. applicant_guardian

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: บิดา มารดา ผู้ปกครองของผู้สมัคร ช่องทางติดต่อ
- ในเล่มโครงงาน 1: `ApplicantGuardian`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| applicant_guardian_id | PK | SERIAL | รหัสผู้ปกครอง |  |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |  |
| role |  | VARCHAR | บิดา/มารดา/ผู้ปกครอง |  |
| relationship |  | VARCHAR | ความสัมพันธ์ |  |
| citizen_id |  | VARCHAR | เลขบัตรประชาชน |  |
| prefix |  | VARCHAR | คำนำหน้า |  |
| first_name_th |  | VARCHAR | ชื่อ |  |
| last_name_th |  | VARCHAR | นามสกุล |  |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |  |
| dob |  | DATE | วันเกิด |  |
| gender |  | VARCHAR | เพศ |  |
| email |  | VARCHAR | อีเมล |  |
| phone_number |  | VARCHAR | เบอร์โทร |  |
| ethnicity |  | VARCHAR | เชื้อชาติ |  |
| nationality |  | VARCHAR | สัญชาติ |  |
| religion |  | VARCHAR | ศาสนา |  |
| occupation |  | VARCHAR | อาชีพ |  |
| workplace |  | VARCHAR | สถานที่ทำงาน |  |
| monthly_income |  | NUMERIC | รายได้ต่อเดือน |  |
| address_same_as |  | VARCHAR | ที่อยู่เดียวกับใคร |  |
| is_primary_contact |  | BOOLEAN | ผู้ติดต่อหลัก |  |

#### 6. applicant_health

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ข้อมูลสุขภาพของผู้สมัคร 1 แถวต่อใบสมัคร
- ในเล่มโครงงาน 1: `ApplicantHealth`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| applicant_health_id | PK | SERIAL | รหัสข้อมูลสุขภาพ |  |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |  |
| blood_type |  | VARCHAR | หมู่เลือด |  |
| weight |  | NUMERIC | น้ำหนัก (กก.) |  |
| height |  | NUMERIC | ส่วนสูง (ซม.) |  |
| chronic_disease |  | TEXT | โรคประจำตัว |  |
| drug_allergy |  | TEXT | แพ้ยา |  |
| food_allergy |  | TEXT | แพ้อาหาร |  |

#### 7. application_document

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: เอกสารแนบใบสมัคร และผลตรวจของเจ้าหน้าที่
- ในเล่มโครงงาน 1: `ApplicationDocument`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| application_document_id | PK | SERIAL | รหัสเอกสาร |  |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |  |
| field_definition_id | FK | INTEGER | ชนิดเอกสาร (field_definition) |  |
| file_path |  | VARCHAR | ที่เก็บไฟล์ |  |
| file_name |  | VARCHAR | ชื่อไฟล์ |  |
| mime_type |  | VARCHAR | ชนิดไฟล์ |  |
| file_size |  | INTEGER | ขนาดไฟล์ |  |
| uploaded_at |  | TIMESTAMP | เวลาที่อัปโหลด |  |
| verify_status |  | VARCHAR | ผลตรวจเอกสาร |  |
| verified_by | FK | VARCHAR | ผู้ตรวจ |  |
| verified_at |  | TIMESTAMP | เวลาที่ตรวจ |  |
| reject_reason |  | TEXT | เหตุผลที่ไม่ผ่าน |  |

#### 8. application_status_history

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ประวัติการเปลี่ยนสถานะ ใช้ย้อนกลับรายการ
- ในเล่มโครงงาน 1: `ApplicationStatusHistory`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| application_status_history_id | PK | SERIAL | รหัสประวัติ |  |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |  |
| from_status |  | VARCHAR | สถานะเดิม |  |
| to_status |  | VARCHAR | สถานะใหม่ |  |
| changed_by | FK | VARCHAR | ผู้เปลี่ยน |  |
| changed_at |  | TIMESTAMP | เวลาที่เปลี่ยน |  |
| note |  | TEXT | หมายเหตุ |  |

#### 9. exam_room

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มม่วง · ลา/บัตร ต้องถามก่อน (ยังไม่มีไฟล์ final ของแคร์) ของแคร์
- คำอธิบาย: ห้องสอบของแต่ละรอบ ชี้ไปห้องกายภาพที่ใช้สอบ
- ในเล่มโครงงาน 1: ไม่มี (ตารางใหม่)

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| exam_room_id | PK | — | รหัสห้องสอบ |  |
| admission_round_id | FK | — | ใช้สอบในรอบไหน |  |
| school_room_id | FK | — | ห้องจริงที่ใช้สอบ |  |
| name |  | — | ชื่อห้องสอบ |  |
| capacity |  | — | ที่นั่งสอบ |  |

### ตารางงานทะเบียนนักเรียนและการตั้งค่าทะเบียน (9)

#### 10. student

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← student · ใช้ตารางทีม B
- คำอธิบาย: นักเรียนที่มอบตัวแล้ว ข้อมูลตัวบุคคล สถานะ การจำหน่ายออก
- ในเล่มโครงงาน 1: `Student`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_id | PK | SERIAL | รหัสภายในระบบ |  |
| student_code | UK | VARCHAR | รหัสนักเรียน |  |
| citizen_id | UK | VARCHAR | เลขบัตรประชาชน |  |
| prefix |  | VARCHAR | คำนำหน้า |  |
| first_name_th |  | VARCHAR | ชื่อ |  |
| last_name_th |  | VARCHAR | นามสกุล |  |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |  |
| dob |  | DATE | วันเกิด |  |
| gender |  | VARCHAR | เพศ |  |
| email |  | VARCHAR | อีเมล |  |
| phone_number |  | VARCHAR | เบอร์โทร |  |
| ethnicity |  | VARCHAR | เชื้อชาติ |  |
| nationality |  | VARCHAR | สัญชาติ |  |
| religion |  | VARCHAR | ศาสนา |  |
| from_application_id | FK | INTEGER | มาจากใบสมัครใบไหน |  |
| entry_date |  | DATE | วันที่เข้าเรียน |  |
| graduation_date |  | DATE | วันที่จบการศึกษา |  |
| status |  | VARCHAR | สถานะนักเรียน (5 ค่า) |  |
| status_changed_at |  | TIMESTAMP | เวลาเปลี่ยนสถานะ |  |
| status_effective_date |  | DATE | วันที่สถานะมีผล |  |
| destination_school |  | VARCHAR | สถานศึกษาปลายทาง |  |
| status_note |  | TEXT | เหตุผลจำหน่ายออก |  |
| prev_school_name |  | VARCHAR | สถานศึกษาเดิม |  |
| transfer_in_note |  | TEXT | หมายเหตุรับย้าย |  |
| last_edited_by | FK | VARCHAR | ผู้แก้ล่าสุด |  |
| last_edited_at |  | TIMESTAMP | เวลาแก้ล่าสุด |  |
| prev_school_province |  | VARCHAR | จังหวัดโรงเรียนเดิม |  |
| prev_degree |  | VARCHAR | วุฒิที่จบ |  |
| gpax |  | NUMERIC | เกรดเฉลี่ยสะสม |  |
| extra_fields |  | JSONB | ช่องเพิ่มเติม (JSON) |  |

#### 11. student_address

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ที่อยู่นักเรียน คัดลอกจากใบสมัครตอนมอบตัว
- ในเล่มโครงงาน 1: `StudentAddress`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_address_id | PK | SERIAL | รหัสที่อยู่ |  |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |  |
| address_type |  | VARCHAR | ตามทะเบียน/ปัจจุบัน |  |
| house_code |  | VARCHAR | รหัสทะเบียนบ้าน |  |
| house_no |  | VARCHAR | บ้านเลขที่ |  |
| moo |  | VARCHAR | หมู่ |  |
| soi |  | VARCHAR | ซอย |  |
| street |  | VARCHAR | ถนน |  |
| sub_district_id | FK | INTEGER | ตำบล/แขวง (อำเภอ จังหวัด รหัสไปรษณีย์ ดูจาก sub_district) |  |
| phone_number |  | VARCHAR | เบอร์โทรของที่อยู่นี้ |  |

#### 12. student_health

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: สุขภาพนักเรียน คัดลอกจากใบสมัครตอนมอบตัว
- ในเล่มโครงงาน 1: `StudentHealth`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_health_id | PK | SERIAL | รหัสข้อมูลสุขภาพ |  |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |  |
| blood_type |  | VARCHAR | หมู่เลือด |  |
| weight |  | NUMERIC | น้ำหนัก (กก.) |  |
| height |  | NUMERIC | ส่วนสูง (ซม.) |  |
| chronic_disease |  | TEXT | โรคประจำตัว |  |
| drug_allergy |  | TEXT | แพ้ยา |  |
| food_allergy |  | TEXT | แพ้อาหาร |  |

#### 13. student_guardian

- สถานะ: ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว)
- ป้ายในผัง: ⚠️ ชน C: ParentStudentLink (ผู้ปกครอง · is_primary ซ้ำ) · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: ผู้ปกครองของนักเรียน คัดลอกจากใบสมัคร ไม่มีตารางคั่น
- ในเล่มโครงงาน 1: `StudentGuardian`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_guardian_id | PK | SERIAL | รหัสผู้ปกครอง |  |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |  |
| role |  | VARCHAR | บิดา/มารดา/ผู้ปกครอง |  |
| relationship |  | VARCHAR | ความสัมพันธ์ |  |
| citizen_id |  | VARCHAR | เลขบัตรประชาชน |  |
| prefix |  | VARCHAR | คำนำหน้า |  |
| first_name_th |  | VARCHAR | ชื่อ |  |
| last_name_th |  | VARCHAR | นามสกุล |  |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |  |
| dob |  | DATE | วันเกิด |  |
| gender |  | VARCHAR | เพศ |  |
| email |  | VARCHAR | อีเมล |  |
| phone_number |  | VARCHAR | เบอร์โทร |  |
| ethnicity |  | VARCHAR | เชื้อชาติ |  |
| nationality |  | VARCHAR | สัญชาติ |  |
| religion |  | VARCHAR | ศาสนา |  |
| occupation |  | VARCHAR | อาชีพ |  |
| workplace |  | VARCHAR | สถานที่ทำงาน |  |
| monthly_income |  | NUMERIC | รายได้ต่อเดือน |  |
| address_same_as |  | VARCHAR | ที่อยู่เดียวกับใคร |  |
| is_primary_contact |  | BOOLEAN | ผู้ติดต่อหลัก |  |

#### 14. student_document

- สถานะ: ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว)
- ป้ายในผัง: ⚠️ ชน C: FileObject · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: เอกสารของนักเรียน คัดลอกจากเอกสารใบสมัครตอนมอบตัว
- ในเล่มโครงงาน 1: `StudentDocument`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_document_id | PK | SERIAL | รหัสเอกสาร |  |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |  |
| field_definition_id | FK | INTEGER | ชนิดเอกสาร (field_definition) |  |
| file_path |  | VARCHAR | ที่เก็บไฟล์ |  |
| file_name |  | VARCHAR | ชื่อไฟล์ |  |
| mime_type |  | VARCHAR | ชนิดไฟล์ |  |
| file_size |  | INTEGER | ขนาดไฟล์ |  |
| uploaded_at |  | TIMESTAMP | เวลาที่อัปโหลด |  |
| verify_status |  | VARCHAR | ผลตรวจเอกสาร |  |
| verified_by | FK | VARCHAR | ผู้ตรวจ |  |
| verified_at |  | TIMESTAMP | เวลาที่ตรวจ |  |
| reject_reason |  | TEXT | เหตุผลที่ไม่ผ่าน |  |

#### 15. student_status_history

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ประวัติการเปลี่ยนสถานะนักเรียน ใช้ย้อนกลับรายการ
- ในเล่มโครงงาน 1: `StudentStatusHistory`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_status_history_id | PK | SERIAL | รหัสประวัติ |  |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |  |
| from_status |  | VARCHAR | สถานะเดิม |  |
| to_status |  | VARCHAR | สถานะใหม่ |  |
| changed_by | FK | VARCHAR | ผู้เปลี่ยน |  |
| changed_at |  | TIMESTAMP | เวลาที่เปลี่ยน |  |
| note |  | TEXT | หมายเหตุ |  |

#### 16. student_class_history

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← student_classroom · ใช้ตารางทีม B
- คำอธิบาย: ประวัติห้องของนักเรียน เริ่ม-สิ้นสุด เลขที่
- ในเล่มโครงงาน 1: `StudentClassHistory`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_class_history_id | PK | SERIAL | รหัสประวัติห้อง |  |
| student_id | FK | INTEGER | นักเรียนคนไหน |  |
| classroom_id | FK | INTEGER | อยู่ห้องเรียนไหน |  |
| class_no |  | INTEGER | เลขที่ในห้อง |  |
| start_date |  | DATE | เริ่มอยู่ห้องนี้ |  |
| end_date |  | DATE | ออกจากห้องนี้ |  |

#### 17. classroom

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← classroom · ใช้ตารางทีม B
- คำอธิบาย: ห้องเรียนต่อปีการศึกษา ระดับชั้น เลขห้อง
- ในเล่มโครงงาน 1: `Classroom`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| classroom_id | PK | SERIAL | รหัสห้องเรียน |  |
| academic_year | FK | INTEGER | ปีการศึกษา |  |
| education_level_id | FK | INTEGER | ระดับชั้น |  |
| room_no |  | INTEGER | เลขห้อง |  |
| study_program_id | FK | INTEGER | แผนการเรียน (ห้ามว่าง) |  |
| capacity |  | INTEGER | ความจุห้อง |  |
| school_room_id | FK | INTEGER | ใช้ห้องกายภาพไหน |  |
| display_name |  | — | ชื่อพิเศษ เช่น ห้อง EP | A |
| (academic_year, education_level_id, room_no) | UK | — | ห้องเดียวกันห้ามซ้ำในปีเดียวกัน | A |

#### 18. classroom_homeroom_teacher

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← homeroom_teacher · ใช้ตารางทีม B ⚠️ ชน C: TeacherResponsibility (ครูที่ปรึกษา × นักเรียน × ภาค) · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: ครูประจำชั้นของห้อง ห้องหนึ่งหลายครู ครู 1 ห้องต่อปี
- ในเล่มโครงงาน 1: `ClassroomHomeroomTeacher`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| classroom_homeroom_teacher_id | PK | SERIAL | รหัสรายการ |  |
| classroom_id | FK | INTEGER | ห้องเรียนไหน |  |
| employee_id | FK | INTEGER | ครูคนไหน |  |
| academic_year | FK | INTEGER | ปีการศึกษา |  |

### ตารางการตั้งค่าโรงเรียนและตารางที่เกี่ยวข้อ (19)

#### 19. school_data

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มส้ม · ตั้งค่าโรงเรียน ของแคร์
- คำอธิบาย: ข้อมูลโรงเรียน (โรงเรียนเดียว มีแถวเดียว) · รวม SchoolData + SchoolAddress เดิมของแคร์ · ตัดรหัส สพฐ. (plan 213)
- ในเล่มโครงงาน 1: `SchoolData`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| school_data_id | PK | SERIAL | รหัสโรงเรียน |  |
| school_name_th |  | VARCHAR | ชื่อโรงเรียน (ไทย) |  |
| school_name_en |  | VARCHAR | ชื่อโรงเรียน (อังกฤษ) |  |
| house_no |  | VARCHAR | บ้านเลขที่ |  |
| moo |  | VARCHAR | หมู่ที่ |  |
| soi |  | VARCHAR | ซอย |  |
| street |  | VARCHAR | ถนน |  |
| sub_district_id | FK | INTEGER | ตำบล/แขวง |  |

#### 20. education_stage

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← grade_level (ม.ต้น/ม.ปลาย) · ใช้ตารางทีม B
- คำอธิบาย: ช่วงชั้น เช่น มัธยมต้น มัธยมปลาย ใช้ร่วมระดับชั้นและแผนการเรียน
- ในเล่มโครงงาน 1: `EducationStage`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| education_stage_id | PK | SERIAL | รหัสช่วงชั้น |  |
| stage_code | UK | VARCHAR | รหัสย่อ เช่น LOWER_SECONDARY |  |
| stage_name_th |  | VARCHAR | ชื่อไทย เช่น มัธยมต้น |  |
| stage_name_en |  | VARCHAR | ชื่ออังกฤษ |  |
| display_order |  | INTEGER | ลำดับแสดง |  |
| is_active |  | BOOLEAN | เปิดรับช่วงชั้นนี้ไหม |  |

#### 21. education_level

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← grade_level · ใช้ตารางทีม B
- คำอธิบาย: ระดับชั้นแถวละชั้น (ม.1–ม.6 อนาคตประถม) ใช้ร่วมสองฝั่ง · เลื่อนชั้นผ่านชั้นถัดไป 🟡
- ในเล่มโครงงาน 1: `EducationLevels`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| education_level_id | PK | SERIAL | รหัสระดับชั้น |  |
| level_code | UK | VARCHAR | รหัสย่อ 🟡 |  |
| level_name_th |  | VARCHAR | ชื่อไทย เช่น ม.1 |  |
| level_name_en |  | VARCHAR | ชื่ออังกฤษ |  |
| education_stage_id | FK | INTEGER | ช่วงชั้นของระดับนี้ |  |
| next_education_level_id | FK | INTEGER | ชั้นถัดไป ว่าง=จบ |  |

#### 22. academic_year

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← academic_year · ใช้ตารางทีม B
- คำอธิบาย: ปีการศึกษา ใช้ร่วมสองฝั่ง (แทนกล่องผีทีม A) · โรงเรียนเดียว ไม่มี schoolID 🟡
- ในเล่มโครงงาน 1: `AcademicYears`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| academic_year | PK | INTEGER | ปี พ.ศ. (2569) | A |
| is_active |  | BOOLEAN | ใช้งานอยู่ 🟡 |  |

#### 23. semester

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← semester · ใช้ตารางทีม B
- คำอธิบาย: ภาคเรียนของปีการศึกษา · ภาคที่ 1, 2 ห้ามซ้ำในปีเดียวกัน 🟡
- ในเล่มโครงงาน 1: `Semesters`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| semester_id | PK | SERIAL | รหัสภาคเรียน |  |
| academic_year | FK | INTEGER | ปีการศึกษา |  |
| semester_no |  | INTEGER | ภาคที่ (1, 2) |  |
| start_date |  | DATE | วันเปิดภาค 🟡 |  |
| end_date |  | DATE | วันปิดภาค 🟡 |  |
| is_current |  | — | ภาคปัจจุบัน (1 ภาค) | A |
| (academic_year, semester_no) | UK | — | ภาคที่ห้ามซ้ำในปีเดียวกัน | A |

#### 24. school_schedule

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มส้ม · ตั้งค่าโรงเรียน ของแคร์
- คำอธิบาย: เวลาเข้า-ออกโรงเรียนและวันเรียน แยกตามระดับชั้น แผนการเรียน รายภาค
- ในเล่มโครงงาน 1: `SchoolSchedule`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| school_schedule_id | PK | SERIAL | รหัสชุดเวลาเรียน |  |
| semester_id | FK | INTEGER | ภาคเรียน |  |
| education_level_id | FK | — | ระดับชั้น |  |
| study_program_id | FK | — | แผน (ว่าง = ทุกแผน) |  |
| class_start_time |  | TIME | เวลาเริ่มเรียน 🟡 |  |
| class_end_time |  | TIME | เวลาเลิกเรียน 🟡 |  |
| gate_open_time |  | TIME | เวลาเปิดประตู 🟡 |  |
| absent_time |  | TIME | เวลานับขาด 🟡 |  |
| late_after_minutes |  | INTEGER | สายหลังกี่นาที 🟡 |  |
| early_leave_before_minutes |  | INTEGER | กลับก่อนกี่นาที 🟡 |  |
| study_days |  | VARCHAR | วันในสัปดาห์ (1–7) |  |
| (semester_id, education_level_id, study_program_id) | UK | — | ห้ามซ้ำในภาคเดียวกัน |  |

#### 25. school_calendar

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← school_holiday · ใช้ตารางทีม B
- คำอธิบาย: ปฏิทินโรงเรียน: เหตุการณ์ในปีการศึกษา 🟡
- ในเล่มโครงงาน 1: `SchoolCalendar`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| school_calendar_id | PK | SERIAL | รหัสเหตุการณ์ |  |
| academic_year | FK | INTEGER | ปีการศึกษา (เก็บไว้ เพราะงานช่วงปิดภาคไม่อยู่ในภาคเรียนไหน) |  |
| event_name |  | VARCHAR | ชื่อเหตุการณ์ 🟡 |  |
| event_start_date |  | DATE | วันเริ่ม |  |
| event_end_date |  | DATE | วันสิ้นสุด |  |
| event_type |  | VARCHAR | ประเภท (4 ค่า) |  |
| education_level_id | FK | — | ระดับชั้น (ว่าง = ทุกชั้น) | A |

#### 26. study_program

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มส้ม · ตั้งค่าโรงเรียน ของแคร์
- คำอธิบาย: แผนการเรียนในระดับการศึกษาหนึ่ง แถวเดียวถาวร
- ในเล่มโครงงาน 1: `StudyProgram`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| study_program_id | PK | SERIAL | รหัสแผนการเรียน |  |
| name |  | VARCHAR | ชื่อแผนการเรียน |  |
| education_stage_id | FK | INTEGER | ช่วงชั้นของแผน |  |
| is_active |  | BOOLEAN | เปิดใช้ไหม |  |
| note |  | TEXT | หมายเหตุ |  |

#### 27. school_room

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← room · ใช้ตารางทีม B
- คำอธิบาย: ห้องกายภาพ ชื่อ อาคาร ชั้น ความจุ สเปกห้องสอบ
- ในเล่มโครงงาน 1: `SchoolRoom`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| school_room_id | PK | SERIAL | รหัสห้อง |  |
| name |  | VARCHAR | ชื่อห้อง |  |
| building_id | FK | INTEGER | อยู่อาคารไหน |  |
| floor |  | INTEGER | ชั้น |  |
| capacity |  | INTEGER | ความจุที่นั่ง |  |
| exam_capacity |  | INTEGER | ที่นั่งสอบ |  |
| is_exam_room |  | BOOLEAN | ใช้จัดสอบได้ไหม |  |
| exam_rows |  | INTEGER | แถวที่นั่งสอบ |  |
| exam_cols |  | INTEGER | คอลัมน์ที่นั่งสอบ |  |
| room_code | UK | — | รหัสห้อง ห้ามซ้ำ | A |
| short_name |  | — | ชื่อย่อ | A |
| room_type |  | — | ประเภทห้อง (6 ค่า) | A |
| max_classes |  | — | ใช้พร้อมกันได้กี่ห้อง | A |
| is_active |  | — | ยังใช้งานอยู่ | A |

#### 28. building

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← room · ใช้ตารางทีม B
- คำอธิบาย: อาคารของโรงเรียน ห้องกายภาพชี้มาที่นี่ จำนวนห้องนับจาก SchoolRoom
- ในเล่มโครงงาน 1: `Building`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| building_id | PK | SERIAL | รหัสอาคาร |  |
| building_no | UK | VARCHAR | เลขอาคาร |  |
| name |  | VARCHAR | ชื่ออาคาร |  |
| floor_count |  | INTEGER | จำนวนชั้น |  |
| is_active |  | BOOLEAN | ใช้งานอยู่ไหม |  |

#### 29. country

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มชมพู · ข้อมูลอ้างอิงที่อยู่ ของแคร์
- คำอธิบาย: ประเทศ (ข้อมูลอ้างอิงสำหรับที่อยู่)
- ในเล่มโครงงาน 1: `Countries`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| country_id | PK | SERIAL | รหัสประเทศ |  |
| country_name_th |  | VARCHAR | ชื่อประเทศ (ไทย) |  |
| country_name_en |  | VARCHAR | ชื่อประเทศ (อังกฤษ) |  |

#### 30. province

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มชมพู · ข้อมูลอ้างอิงที่อยู่ ของแคร์
- คำอธิบาย: จังหวัด
- ในเล่มโครงงาน 1: `Provinces`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| province_id | PK | SERIAL | รหัสจังหวัด |  |
| country_id | FK | INTEGER | ประเทศที่สังกัด |  |
| province_name_th |  | VARCHAR | ชื่อ (ไทย) |  |
| province_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |

#### 31. district

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มชมพู · ข้อมูลอ้างอิงที่อยู่ ของแคร์
- คำอธิบาย: อำเภอ/เขต
- ในเล่มโครงงาน 1: `Districts`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| district_id | PK | SERIAL | รหัสอำเภอ/เขต |  |
| province_id | FK | INTEGER | จังหวัดที่สังกัด |  |
| district_name_th |  | VARCHAR | ชื่อ (ไทย) |  |
| district_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |

#### 32. sub_district

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มชมพู · ข้อมูลอ้างอิงที่อยู่ ของแคร์
- คำอธิบาย: ตำบล/แขวง
- ในเล่มโครงงาน 1: `SubDistricts`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| sub_district_id | PK | SERIAL | รหัสตำบล/แขวง |  |
| district_id | FK | INTEGER | อำเภอที่สังกัด |  |
| sub_district_name_th |  | VARCHAR | ชื่อ (ไทย) |  |
| sub_district_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| zip_code |  | VARCHAR | รหัสไปรษณีย์ |  |

#### 33. field_definition

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ตั้งค่าช่องในฟอร์ม (เปิด/ปิด · บังคับกรอก · ชื่อที่แสดง · ลำดับ) ไม่ใช่ตัวข้อมูลผู้สมัคร คำตอบเก็บในคอลัมน์ของ Application / Student ตาม fieldKey
- ในเล่มโครงงาน 1: `FieldDefinition`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| field_definition_id | PK | SERIAL | รหัสช่องข้อมูล |  |
| form_type |  | VARCHAR | ฟอร์มสมัคร/นักเรียน |  |
| section_key |  | VARCHAR | หมวดข้อมูล |  |
| group_name |  | VARCHAR | กลุ่มย่อย |  |
| field_key |  | VARCHAR | รหัสช่อง |  |
| label_th |  | VARCHAR | ชื่อช่อง (ไทย) |  |
| label_en |  | VARCHAR | ชื่อช่อง (อังกฤษ) |  |
| field_no |  | VARCHAR | เลขกำกับช่อง |  |
| is_required |  | BOOLEAN | บังคับกรอกไหม |  |
| is_header |  | BOOLEAN | เป็นหัวข้อกลุ่ม |  |
| display_order |  | INTEGER | ลำดับแสดง |  |
| is_active |  | BOOLEAN | เปิดใช้ไหม |  |

#### 34. student_column_setting

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ตั้งว่าหน้ารายชื่อนักเรียนโชว์คอลัมน์ไหน ข้อมูลจริงอยู่ในตาราง Student
- ในเล่มโครงงาน 1: `StudentColumnSetting`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| student_column_setting_id | PK | SERIAL | รหัสคอลัมน์ |  |
| label_th |  | VARCHAR | ชื่อที่แสดง |  |
| field_key |  | VARCHAR | ฟิลด์ที่ดึงมาแสดง |  |
| is_visible |  | BOOLEAN | แสดงหรือซ่อน |  |
| is_primary |  | BOOLEAN | คอลัมน์หลัก |  |
| is_locked |  | BOOLEAN | คอลัมน์ระบบ ลบไม่ได้ |  |
| align |  | VARCHAR | การจัดชิด |  |
| display_order |  | INTEGER | ลำดับแสดง |  |

#### 35. email_template

- สถานะ: ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว)
- ป้ายในผัง: ⚠️ ชน C: Notification · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: แบบร่างอีเมลสำเร็จรูปสำหรับแจ้งผลผู้ปกครอง
- ในเล่มโครงงาน 1: `EmailTemplate`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| template_key | PK | VARCHAR | รหัสแบบร่าง |  |
| label |  | VARCHAR | ชื่อแบบร่าง |  |
| subject |  | VARCHAR | หัวเรื่องอีเมล |  |
| body |  | TEXT | เนื้อหาอีเมล |  |

#### 36. system_setting

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มฟ้า ของเนยสด
- คำอธิบาย: ค่าตั้งค่าระบบ เช่น รูปแบบรหัสนักเรียน
- ในเล่มโครงงาน 1: `SystemSetting`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| setting_key | PK | VARCHAR | ชื่อค่าตั้งค่า |  |
| value |  | TEXT | ค่าที่ตั้งไว้ |  |
| description |  | TEXT | คำอธิบาย |  |
| updated_at |  | TIMESTAMP | แก้ไขล่าสุด |  |

#### 37. activity_log

- สถานะ: ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว)
- ป้ายในผัง: ⚠️ ชน C: ChangeLog · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: ประวัติการทำรายการของเจ้าหน้าที่
- ในเล่มโครงงาน 1: `ActivityLog`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| activity_log_id | PK | SERIAL | รหัสรายการ |  |
| occurred_at |  | TIMESTAMP | เวลาที่ทำ |  |
| action |  | VARCHAR | สิ่งที่ทำ |  |
| status |  | VARCHAR | ผลรายการ |  |
| user_name |  | VARCHAR | ผู้ทำรายการ |  |
| action_type |  | VARCHAR | ชนิดรายการ |  |
| target_type |  | VARCHAR | เป้าหมายชนิดไหน |  |
| target_id |  | VARCHAR | เป้าหมายตัวไหน |  |

### ตารางงานบุคลากร (9)

#### 38. employee

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← app_user (ชื่อครู) · ใช้ตารางทีม B
- คำอธิบาย: ข้อมูลหลักของบุคลากร/ครู (ตารางแม่ของตารางบุคลากรทุกตาราง)
- ในเล่มโครงงาน 1: `Employees`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| employee_id | PK | SERIAL | รหัสบุคลากร |  |
| title_th |  | VARCHAR | คำนำหน้าชื่อ (ไทย) |  |
| title_en |  | VARCHAR | คำนำหน้า (อังกฤษ) |  |
| first_name_th |  | VARCHAR | ชื่อ (ไทย) |  |
| last_name_th |  | VARCHAR | นามสกุล (ไทย) |  |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |  |
| id_type |  | VARCHAR | ประเภทบัตร/พาสปอร์ต |  |
| id_number |  | VARCHAR | เลขบัตร/เลขพาสปอร์ต |  |
| dob |  | DATE | วันเกิด |  |
| gender |  | VARCHAR | เพศ: ชาย / หญิง |  |
| blood_group |  | VARCHAR | หมู่เลือด |  |
| nationality |  | VARCHAR | สัญชาติ |  |
| religion |  | VARCHAR | ศาสนา |  |
| phone_number |  | VARCHAR | เบอร์โทรศัพท์ |  |
| email |  | VARCHAR | อีเมล |  |
| role |  | VARCHAR | บทบาท: บุคลากร / ครู |  |
| is_completed |  | BOOLEAN | ข้อมุลที่กรอกมาครบไหม |  |

#### 39. education

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: ประวัติการศึกษาของบุคลากร (1 คนมีได้หลายแถว)
- ในเล่มโครงงาน 1: `Education`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| education_id | PK | SERIAL | รหัสประวัติการศึกษา |  |
| employee_id | FK | INTEGER | บุคลากร |  |
| degree |  | VARCHAR | ระดับวุฒิการศึกษา |  |
| major |  | VARCHAR | สาขาวิชา/วิชาเอก |  |
| institution |  | VARCHAR | สถานศึกษา |  |
| graduate_year |  | INTEGER | ปีที่สำเร็จการศึกษา |  |
| gpa |  | NUMERIC | เกรดเฉลี่ยสะสม |  |

#### 40. royal_decoration

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: เครื่องราชอิสริยาภรณ์ที่บุคลากรได้รับ
- ในเล่มโครงงาน 1: `RoyalDecorations`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| royal_decoration_id | PK | SERIAL | รหัสรายการ |  |
| employee_id | FK | INTEGER | บุคลากรผู้ได้รับ |  |
| decoration_class |  | VARCHAR | ชั้นเครื่องราชฯ |  |
| date_received |  | DATE | วันที่ได้รับ |  |
| year_received |  | INTEGER | ปีที่ได้รับ |  |
| gazette_reference |  | VARCHAR | อ้างอิงราชกิจจาฯ |  |

#### 41. license

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: ใบอนุญาต/ใบประกอบวิชาชีพของบุคลากร
- ในเล่มโครงงาน 1: `License`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| license_id | PK | SERIAL | รหัสใบอนุญาต |  |
| employee_id | FK | INTEGER | บุคลากรผู้ถือ |  |
| license_type |  | VARCHAR | ประเภทใบอนุญาต |  |
| issue_date |  | DATE | วันที่ออก |  |
| expiry_date |  | DATE | วันที่หมดอายุ |  |

#### 42. toeic_score

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: ผลสอบ TOEIC ของบุคลากร
- ในเล่มโครงงาน 1: `ToeicScore`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| toeic_score_id | PK | SERIAL | รหัสผลสอบ |  |
| employee_id | FK | INTEGER | บุคลากรผู้สอบ |  |
| score |  | INTEGER | คะแนนสอบ |  |
| expiry_date |  | DATE | วันที่คะแนนหมดอายุ |  |
| document |  | VARCHAR | ไฟล์หลักฐานผลสอบ |  |

#### 43. job_detail

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← app_user (สังกัด สถานะ) · ใช้ตารางทีม B
- คำอธิบาย: ข้อมูลการทำงาน/ตำแหน่งของบุคลากร
- ในเล่มโครงงาน 1: `JobDetails`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| job_detail_id | PK | SERIAL | รหัสข้อมูลทำงาน |  |
| employee_id | FK | INTEGER | บุคลากร |  |
| position_id | FK | INTEGER | ตำแหน่ง |  |
| department_id | FK | INTEGER | ฝ่ายงานที่สังกัด |  |
| staff_type_id | FK | INTEGER | ประเภทบุคลากร |  |
| start_date |  | DATE | วันเริ่มงาน |  |
| salary |  | NUMERIC | เงินเดือน |  |
| work_status |  | VARCHAR | ทำงานอยู่/ออกแล้ว |  |

#### 44. training

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: ประวัติการอบรม/ศึกษาดูงานของบุคลากร
- ในเล่มโครงงาน 1: `Training`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| training_id | PK | SERIAL | รหัสการอบรม |  |
| employee_id | FK | INTEGER | บุคลากรผู้เข้าอบรม |  |
| training_name |  | VARCHAR | ชื่อหลักสูตร/โครงการ |  |
| training_type |  | VARCHAR | ประเภทการอบรม |  |
| organizer |  | VARCHAR | หน่วยงานผู้จัด |  |
| start_date |  | DATE | วันที่เริ่ม |  |
| end_date |  | DATE | วันที่สิ้นสุด |  |
| hour |  | INTEGER | จำนวนชั่วโมง |  |
| location |  | VARCHAR | สถานที่จัด |  |
| country |  | VARCHAR | ประเทศที่จัด |  |
| province |  | VARCHAR | จังหวัดที่จัด |  |
| cost |  | NUMERIC | ค่าใช้จ่าย |  |

#### 45. family_member

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: สมาชิกครอบครัวของบุคลากร
- ในเล่มโครงงาน 1: `FamilyMember`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| family_member_id | PK | SERIAL | รหัสสมาชิกครอบครัว |  |
| employee_id | FK | INTEGER | บุคลากรเจ้าของ |  |
| title_th |  | VARCHAR | คำนำหน้าชื่อ (ไทย) |  |
| title_en |  | VARCHAR | คำนำหน้า (อังกฤษ) |  |
| first_name_th |  | VARCHAR | ชื่อ (ไทย) |  |
| last_name_th |  | VARCHAR | นามสกุล (ไทย) |  |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |  |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |  |
| phone_number |  | VARCHAR | เบอร์โทรศัพท์ |  |
| relationship |  | VARCHAR | ความสัมพันธ์ |  |
| dob |  | DATE | วันเกิด |  |
| marital_status |  | VARCHAR | สถานภาพสมรส |  |
| life_status |  | VARCHAR | สถานะการมีชีวิต |  |
| career |  | VARCHAR | อาชีพ |  |
| education_level |  | VARCHAR | วุฒิ (ข้อความ) |  |

#### 46. address

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเหลืองอ่อน · ข้อมูลบุคลากร ของแคร์
- คำอธิบาย: ที่อยู่บุคลากร (1 คนหลายที่อยู่ แยกประเภท) · ต้องมีตำบลหรือที่อยู่เต็มอย่างน้อยหนึ่งช่อง
- ในเล่มโครงงาน 1: `Address`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| address_id | PK | SERIAL | รหัสที่อยู่ |  |
| employee_id | FK | INTEGER | บุคลากรเจ้าของ |  |
| house_no |  | VARCHAR | บ้านเลขที่ |  |
| moo |  | VARCHAR | หมู่ที่ |  |
| soi |  | VARCHAR | ซอย |  |
| street |  | VARCHAR | ถนน |  |
| sub_district_id | FK | INTEGER | ตำบล (ว่างได้) |  |
| country_id | FK | INTEGER | ประเทศของที่อยู่ |  |
| address_line |  | TEXT | ที่อยู่ต่างประเทศ |  |
| address_type |  | VARCHAR | ทะเบียนบ้าน/ปัจจุบัน |  |

### ตารางการตั้งค่างานบุคลากร (11)

#### 47. staff_type

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ) ของแคร์
- คำอธิบาย: ประเภทบุคลากร เช่น ข้าราชการครู ครูอัตราจ้าง ผู้บริหาร เจ้าหน้าที่ (หน้า ตั้งค่า > บุคลากร)
- ในเล่มโครงงาน 1: `StaffType`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| staff_type_id | PK | SERIAL | รหัสประเภทบุคลากร |  |
| type_code | UK | VARCHAR | รหัสย่อ เช่น GOV HIRE MGT |  |
| name |  | VARCHAR | ชื่อประเภท |  |
| description |  | TEXT | คำอธิบาย |  |
| color |  | VARCHAR | สีที่ใช้แสดง |  |
| is_active |  | BOOLEAN | เปิดใช้ไหม |  |
| display_order |  | INTEGER | ลำดับแสดง |  |

#### 48. position

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← role (ตำแหน่ง) · ใช้ตารางทีม B
- คำอธิบาย: ตำแหน่ง เช่น ครูผู้ช่วย ครูชำนาญการ ผู้อำนวยการ
- ในเล่มโครงงาน 1: `Position`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| position_id | PK | SERIAL | รหัสตำแหน่ง |  |
| position_code | UK | VARCHAR | รหัสย่อ เช่น T0 T1 DIR |  |
| name |  | VARCHAR | ชื่อตำแหน่ง |  |
| is_active |  | BOOLEAN | เปิดใช้ไหม |  |
| display_order |  | INTEGER | ลำดับแสดง |  |

#### 49. position_staff_type

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ) ของแคร์
- คำอธิบาย: ตำแหน่งหนึ่งอยู่ได้หลายประเภทบุคลากร
- ในเล่มโครงงาน 1: `PositionStaffType`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| position_staff_type_id | PK | SERIAL | รหัสรายการ |  |
| position_id | FK | INTEGER | ตำแหน่งไหน |  |
| staff_type_id | FK | INTEGER | ประเภทบุคลากรไหน |  |
| (position_id, staff_type_id) | UK | — | คู่นี้ซ้ำไม่ได้ |  |

#### 50. department

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← app_user (สังกัด) · ใช้ตารางทีม B กลุ่มสาระใช้ learning_area ของ A (Q2 ตกลงแล้ว)
- คำอธิบาย: ฝ่ายงานของโรงเรียน เช่น ฝ่ายทะเบียน ฝ่ายกิจการนักเรียน มีหัวหน้าได้ (ไม่บังคับ) · กลุ่มสาระใช้ academic.learning_area ของทีม A
- ในเล่มโครงงาน 1: `Department`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| department_id | PK | SERIAL | รหัสฝ่ายงาน |  |
| department_code | UK | VARCHAR | รหัสย่อของฝ่ายงาน |  |
| name |  | VARCHAR | ชื่อฝ่ายงาน |  |
| description |  | TEXT | คำอธิบาย |  |
| color |  | VARCHAR | สีที่ใช้แสดง |  |
| head_employee_id | FK | INTEGER | หัวหน้าฝ่ายงาน (ว่างได้) |  |
| is_active |  | BOOLEAN | เปิดใช้ไหม |  |
| display_order |  | INTEGER | ลำดับแสดง |  |

#### 51. staff_work_time

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ) ของแคร์
- คำอธิบาย: เวลาทำงานปกติของบุคลากร ทั้งโรงเรียนมีแถวเดียว (วันเวลาเข้าออกงาน)
- ในเล่มโครงงาน 1: `StaffWorkTime`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| staff_work_time_id | PK | SERIAL | รหัสตั้งค่า |  |
| work_start |  | TIME | เวลาเข้างาน |  |
| work_end |  | TIME | เวลาเลิกงาน |  |
| lunch_start |  | TIME | เริ่มพักเที่ยง |  |
| lunch_end |  | TIME | สิ้นสุดพักเที่ยง |  |
| ot_start |  | TIME | เริ่มนับโอที |  |
| late_after_minutes |  | INTEGER | สายหลังกี่นาที |  |
| early_out_before_minutes |  | INTEGER | กลับก่อนกี่นาที |  |
| workdays |  | VARCHAR | วันทำงาน เช่น mon,tue,wed,thu,fri |  |

#### 52. shift

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ) ของแคร์
- คำอธิบาย: กะพิเศษ เช่น เวรรถโรงเรียน เวรกลางคืน (กะที่เลยเที่ยงคืน เวลาสิ้นสุดน้อยกว่าเวลาเริ่ม)
- ในเล่มโครงงาน 1: `Shift`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| shift_id | PK | SERIAL | รหัสกะ |  |
| name |  | VARCHAR | ชื่อกะ |  |
| start_time |  | TIME | เวลาเริ่ม |  |
| end_time |  | TIME | เวลาสิ้นสุด |  |

#### 53. app_user

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← app_user · ใช้ตารางทีม B ⚠️ ชน C: app_user ของ C มีบัญชีนักเรียน/ผู้ปกครอง (Q6) · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: ผู้ใช้งานระบบ 1 บุคลากรมีได้ 1 บัญชี ชื่อและตำแหน่งดึงจาก Employees
- ในเล่มโครงงาน 1: `User`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| user_id | PK | SERIAL | รหัสผู้ใช้ |  |
| employee_id | UK | INTEGER | เป็นบัญชีของบุคลากรคนไหน |  |
| access_role |  | VARCHAR | ผู้อำนวยการ/รองผู้อำนวยการ/ผู้ดูแลระบบ/ครู |  |
| is_active |  | BOOLEAN | ใช้งานอยู่ไหม |  |

#### 54. permission

- สถานะ: merge แล้ว (ป้าย ✓ … ใช้ตารางทีม B)
- ป้ายในผัง: ✓ merge A ← role · user_role · ใช้ตารางทีม B
- คำอธิบาย: สิทธิ์การใช้งานแต่ละอย่าง (8 รายการ รวม academic_teach · academic_manage ที่ทีม A ขอ) · ตารางสิทธิ์ตามบทบาทเขียนอยู่ในโค้ด ไม่ได้อยู่ในฐานข้อมูล
- ในเล่มโครงงาน 1: `Permission`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| permission_id | PK | SERIAL | รหัสสิทธิ์ |  |
| permission_key | UK | VARCHAR | view_dashboard / edit_settings ฯลฯ |  |
| label_th |  | VARCHAR | ชื่อสิทธิ์ที่แสดง |  |

#### 55. user_permission

- สถานะ: ⚠️ ชนกับทีมอื่น ยังไม่ได้ตกลง (หัวดำ ชื่อขาว)
- ป้ายในผัง: ⚠️ ชน C: บัญชีนักเรียน/ผู้ปกครอง (Q6) · ฝั่ง A ตกลงแล้ว (Q5) · ยังไม่ได้ตกลงกับทีม C
- คำอธิบาย: สิทธิ์รายบุคคลของผู้ใช้ (1 แถว = ให้สิทธิ์ 1 อย่าง)
- ในเล่มโครงงาน 1: `UserPermission`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| user_permission_id | PK | SERIAL | รหัสรายการ |  |
| user_id | FK | INTEGER | ผู้ใช้คนไหน |  |
| permission_id | FK | INTEGER | ได้สิทธิ์ไหน |  |
| (user_id, permission_id) | UK | — | คู่นี้ซ้ำไม่ได้ |  |

#### 56. signatory

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ) ของแคร์
- คำอธิบาย: ผู้ลงนามในเอกสาร ชื่อและตำแหน่งที่พิมพ์ลงเอกสาร ผูกกับบุคลากรได้ (ว่าง = บุคคลภายนอก)
- ในเล่มโครงงาน 1: `Signatory`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| signatory_id | PK | SERIAL | รหัสผู้ลงนาม |  |
| employee_id | FK | INTEGER | เป็นบุคลากรคนไหน (ว่างได้) |  |
| prefix |  | VARCHAR | คำนำหน้าที่พิมพ์ |  |
| name |  | VARCHAR | ชื่อที่พิมพ์ |  |
| position |  | VARCHAR | ตำแหน่งที่พิมพ์ |  |
| display_order |  | INTEGER | ลำดับ |  |
| is_active |  | BOOLEAN | ใช้งานอยู่ไหม |  |

#### 57. doc_signatory

- สถานะ: ยังไม่เกี่ยวกับ merge · กลุ่มเขียว · ตั้งค่าบุคลากร (ร่าง · รอตรวจ) ของแคร์
- คำอธิบาย: เอกสารชนิดไหนให้ใครลงนามได้ (หนึ่งชนิดมีได้หลายคน)
- ในเล่มโครงงาน 1: `DocSignatory`

| Column | Key | Type | Description | ทีมขอ |
| --- | --- | --- | --- | --- |
| doc_signatory_id | PK | SERIAL | รหัสรายการ |  |
| signatory_id | FK | INTEGER | ผู้ลงนามคนไหน |  |
| doc_type |  | VARCHAR | ชนิดเอกสาร |  |
| (doc_type, signatory_id) | UK | — | คู่นี้ซ้ำไม่ได้ |  |
