# Data Dictionary ฉบับเล่มโครงงาน 1 · ชื่อแบบ snake_case ตาม ER v3

> สร้างด้วยสคริปต์ `materials/ai-bro/tools/erd_v3_datadict.py` เมื่อ 2026-12-15 · **ห้ามแก้มือ** (รันสคริปต์ใหม่แทน)
> ที่มา: `ai-bro/raw/final-report.md` หัวข้อ 3.4.6 (เหมือน `spec/data-dict-by-opencode-doc-layout.docx` 8 พ.ย.)
> เปลี่ยนเฉพาะ **ชื่อตารางและชื่อคอลัมน์** ให้ตรงกับแท็บ v3 ใน `erd/erd-by-claude.drawio` · Key, Type และ Description คงตามเล่มทุกตัวอักษร
> ชื่อที่ไม่มีใน v3 แปลง camelCase เป็น snake_case ตรง ๆ แล้วติด † ไว้ · ฉบับที่ตรงกับผังล่าสุดคือ `data-dict-v3.md`

## ชื่อตาราง: เดิม → ใหม่

| # | ชื่อเดิม (เล่ม) | ชื่อใหม่ (v3) |
|---|---|---|
| ก.1 | AdmissionRound | admission_round |
| ก.2 | AdmissionCoursePlan | admission_course_plan |
| ก.3 | Application | application |
| ก.4 | ApplicantAddress | applicant_address |
| ก.5 | ApplicantGuardian | applicant_guardian |
| ก.6 | ApplicantHealth | applicant_health |
| ก.7 | ApplicationDocument | application_document |
| ก.8 | ApplicationStatusHistory | application_status_history |
| ก.9 | Student | student |
| ก.10 | StudentAddress | student_address |
| ก.11 | StudentHealth | student_health |
| ก.12 | StudentGuardian | student_guardian |
| ก.13 | StudentDocument | student_document |
| ก.14 | StudentStatusHistory | student_status_history |
| ก.15 | StudentClassHistory | student_class_history |
| ก.16 | Classroom | classroom |
| ก.17 | ClassroomHomeroomTeacher | classroom_homeroom_teacher |
| ก.18 | SchoolData | school_data |
| ก.19 | EducationStage | education_stage |
| ก.20 | EducationLevels | education_level |
| ก.21 | AcademicYears | academic_year |
| ก.22 | Semesters | semester |
| ก.23 | SchoolSchedule | school_schedule |
| ก.24 | SchoolCalendar | school_calendar |
| ก.25 | StudyProgram | study_program |
| ก.26 | SchoolRoom | school_room |
| ก.27 | Building | building |
| ก.28 | Countries | country |
| ก.29 | Provinces | province |
| ก.30 | Districts | district |
| ก.31 | SubDistricts | sub_district |
| ก.32 | FieldDefinition | field_definition |
| ก.33 | StudentColumnSetting | student_column_setting |
| ก.34 | EmailTemplate | email_template |
| ก.35 | SystemSetting | system_setting |
| ก.36 | ActivityLog | activity_log |
| ก.37 | Employees | employee |
| ก.38 | Education | education |
| ก.39 | RoyalDecorations | royal_decoration |
| ก.40 | License | license |
| ก.41 | ToeicScore | toeic_score |
| ก.42 | JobDetails | job_detail |
| ก.43 | Training | training |
| ก.44 | FamilyMember | family_member |
| ก.45 | Address | address |
| ก.46 | StaffType | staff_type |
| ก.47 | Position | position |
| ก.48 | PositionStaffType | position_staff_type |
| ก.49 | Department | department |
| ก.50 | StaffWorkTime | staff_work_time |
| ก.51 | Shift | shift |
| ก.52 | User | app_user |
| ก.53 | Permission | permission |
| ก.54 | UserPermission | user_permission |
| ก.55 | Signatory | signatory |
| ก.56 | DocSignatory | doc_signatory |

## พจนานุกรมข้อมูล


พจนานุกรมข้อมูลนี้แจกแจงรายละเอียดคอลัมน์ของตารางฐานข้อมูลทั้ง 56 ตารางในระบบ โดยเรียงลำดับตามกลุ่มตารางเดียวกับในหัวข้อการออกแบบฐานข้อมูล ได้แก่

*ตารางที่ ก.1 ถึง ก.8 เป็นกลุ่มตารางงานรับสมัครนักเรียน*

*ตารางที่ ก.9 ถึง ก.17 เป็นกลุ่มตารางงานทะเบียนนักเรียนและการตั้งค่าทะเบียน*

*ตารางที่ ก.18 ถึง ก.36 เป็นกลุ่มตารางการตั้งค่าโรงเรียนและตารางที่เกี่ยวข้อ*

*ตารางที่ ก.37 ถึง ก.45 เป็นกลุ่มตารางงานบุคลากร*

*ตารางที่ ก.46 ถึง ก.56 เป็นกลุ่มตารางการตั้งค่างานบุคลากร*

### ตารางที่ ก.1 admission_round

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| admission_round_id | PK | SERIAL | รหัสรอบรับสมัคร |
| academic_year | FK | INTEGER | ปีการศึกษา |
| name |  | VARCHAR | ชื่อรอบ |
| apply_start |  | DATE | วันเปิดรับสมัคร |
| apply_end |  | DATE | วันปิดรับสมัคร |
| exam_date |  | DATE | วันสอบ |
| announce_date |  | DATE | วันประกาศผล |
| report_date |  | DATE | วันรายงานตัว |
| enroll_date |  | DATE | วันมอบตัว |
| is_open |  | BOOLEAN | เปิดรับอยู่ไหม |
| created_at |  | TIMESTAMP | วันที่สร้าง |

### ตารางที่ ก.2 admission_course_plan

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| admission_course_plan_id | PK | SERIAL | รหัสแผนการเรียน |
| admission_round_id | FK | INTEGER | อยู่ในรอบรับสมัครไหน |
| study_program_id | FK | INTEGER | แผนการเรียนไหน |
| capacity |  | INTEGER | จำนวนที่รับ |
| regulations |  | TEXT | ระเบียบการรับสมัคร |
| fee_amount |  | NUMERIC | ค่าสมัคร |

### ตารางที่ ก.3 application

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| application_id | PK | SERIAL | รหัสใบสมัคร |
| applicant_code | UK | VARCHAR | รหัสผู้สมัคร |
| citizen_id |  | VARCHAR | รหัสบัตรประชาชน |
| prefix |  | VARCHAR | คำนำหน้า |
| first_name_th |  | VARCHAR | ชื่อ |
| last_name_th |  | VARCHAR | นามสกุล |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |
| dob |  | DATE | วันเกิด |
| gender |  | VARCHAR | เพศ |
| email |  | VARCHAR | อีเมลผู้สมัคร |
| phone_number |  | VARCHAR | เบอร์ผู้สมัคร |
| ethnicity |  | VARCHAR | เชื้อชาติ |
| nationality |  | VARCHAR | สัญชาติ |
| religion |  | VARCHAR | ศาสนา |
| admission_round_id | FK | INTEGER | สมัครในรอบไหน |
| admission_course_plan_id | FK | INTEGER | สมัครแผนไหน |
| prev_school_name |  | VARCHAR | โรงเรียนเดิม |
| prev_school_province |  | VARCHAR | จังหวัดโรงเรียนเดิม |
| prev_degree |  | VARCHAR | วุฒิที่จบ |
| gpax |  | NUMERIC | เกรดเฉลี่ยสะสม |
| score_raw |  | NUMERIC | คะแนนสอบดิบ |
| status |  | VARCHAR | สถานะการสมัคร |
| fee_paid |  | BOOLEAN | จ่ายค่าสมัครแล้ว |
| fee_paid_at |  | TIMESTAMP | เวลาที่จ่าย |
| payment_slip_url |  | VARCHAR | สลิปชำระเงิน |
| reserve_rank |  | INTEGER | ลำดับตัวสำรอง |
| extra_fields |  | JSONB | ช่องเพิ่มเติม (JSON) |
| last_edited_at |  | TIMESTAMP | เวลาแก้ล่าสุด |
| applied_at |  | TIMESTAMP | เวลาที่ยื่นสมัคร |
| status_changed_at |  | TIMESTAMP | เวลาเปลี่ยนสถานะ |
| last_edited_by |  | VARCHAR | ผู้แก้ล่าสุด |
| fee_verified_by |  | VARCHAR | ผู้ตรวจสลิป |

### ตารางที่ ก.4 applicant_address

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| applicant_address_id | PK | SERIAL | รหัสที่อยู่ |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |
| address_type |  | VARCHAR | ตามทะเบียน/ปัจจุบัน |
| house_code |  | VARCHAR | รหัสทะเบียนบ้าน |
| house_no |  | VARCHAR | บ้านเลขที่ |
| moo |  | VARCHAR | หมู่ |
| soi |  | VARCHAR | ซอย |
| street |  | VARCHAR | ถนน |
| sub_district_id | FK | INTEGER | ตำบล/แขวง (อำเภอ จังหวัด รหัสไปรษณีย์ ดูจาก SubDistricts) |
| phone_number |  | VARCHAR | เบอร์โทรของที่อยู่นี้ |

### ตารางที่ ก.5 applicant_guardian

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| applicant_guardian_id | PK | SERIAL | รหัสผู้ปกครอง |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |
| role |  | VARCHAR | บิดา/มารดา/ผู้ปกครอง |
| relationship |  | VARCHAR | ความสัมพันธ์ |
| citizen_id |  | VARCHAR | เลขบัตรประชาชน |
| prefix |  | VARCHAR | คำนำหน้า |
| first_name_th |  | VARCHAR | ชื่อ |
| last_name_th |  | VARCHAR | นามสกุล |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |
| dob |  | DATE | วันเกิด |
| gender |  | VARCHAR | เพศ |
| email |  | VARCHAR | อีเมล |
| phone_number |  | VARCHAR | เบอร์โทร |
| ethnicity |  | VARCHAR | เชื้อชาติ |
| nationality |  | VARCHAR | สัญชาติ |
| religion |  | VARCHAR | ศาสนา |
| occupation |  | VARCHAR | อาชีพ |
| workplace |  | VARCHAR | สถานที่ทำงาน |
| monthly_income |  | NUMERIC | รายได้ต่อเดือน |
| address_same_as |  | VARCHAR | ที่อยู่เดียวกับใคร |
| is_primary_contact |  | BOOLEAN | ผู้ติดต่อหลัก |

### ตารางที่ ก.6 applicant_health

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| applicant_health_id | PK | SERIAL | รหัสข้อมูลสุขภาพ |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |
| blood_type |  | VARCHAR | หมู่เลือด |
| weight |  | NUMERIC | น้ำหนัก (กก.) |
| height |  | NUMERIC | ส่วนสูง (ซม.) |
| chronic_disease |  | TEXT | โรคประจำตัว |
| drug_allergy |  | TEXT | แพ้ยา |
| food_allergy |  | TEXT | แพ้อาหาร |

### ตารางที่ ก.7 application_document

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| application_document_id | PK | SERIAL | รหัสเอกสาร |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |
| field_definition_id | FK | INTEGER | ชนิดเอกสาร (FieldDefinition) |
| file_path |  | VARCHAR | ที่เก็บไฟล์ |
| file_name |  | VARCHAR | ชื่อไฟล์ |
| mime_type |  | VARCHAR | ชนิดไฟล์ |
| file_size |  | INTEGER | ขนาดไฟล์ |
| uploaded_at |  | TIMESTAMP | เวลาที่อัปโหลด |
| verify_status |  | VARCHAR | ผลตรวจเอกสาร |
| verified_by |  | VARCHAR | ผู้ตรวจ |
| verified_at |  | TIMESTAMP | เวลาที่ตรวจ |
| reject_reason |  | TEXT | เหตุผลที่ไม่ผ่าน |

### ตารางที่ ก.8 application_status_history

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| application_status_history_id | PK | SERIAL | รหัสประวัติ |
| application_id | FK | INTEGER | เป็นของใบสมัครใบไหน |
| from_status |  | VARCHAR | สถานะเดิม |
| to_status |  | VARCHAR | สถานะใหม่ |
| changed_by |  | VARCHAR | ผู้เปลี่ยน |
| changed_at |  | TIMESTAMP | เวลาที่เปลี่ยน |
| note |  | TEXT | หมายเหตุ |

### ตารางที่ ก.9 student

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_id | PK | SERIAL | รหัสภายในระบบ |
| student_code | UK | VARCHAR | รหัสนักเรียน |
| citizen_id | UK | VARCHAR | เลขบัตรประชาชน |
| prefix |  | VARCHAR | คำนำหน้า |
| first_name_th |  | VARCHAR | ชื่อ |
| last_name_th |  | VARCHAR | นามสกุล |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |
| dob |  | DATE | วันเกิด |
| gender |  | VARCHAR | เพศ |
| email |  | VARCHAR | อีเมล |
| phone_number |  | VARCHAR | เบอร์โทร |
| ethnicity |  | VARCHAR | เชื้อชาติ |
| nationality |  | VARCHAR | สัญชาติ |
| religion |  | VARCHAR | ศาสนา |
| from_application_id | FK | INTEGER | มาจากใบสมัครใบไหน |
| entry_date |  | DATE | วันที่เข้าเรียน |
| graduation_date |  | DATE | วันที่จบการศึกษา |
| status |  | VARCHAR | สถานะนักเรียน |
| status_changed_at |  | TIMESTAMP | เวลาเปลี่ยนสถานะ |
| status_effective_date |  | DATE | วันที่สถานะมีผล |
| destination_school |  | VARCHAR | สถานศึกษาปลายทาง |
| status_note |  | TEXT | เหตุผลจำหน่ายออก |
| prev_school_name |  | VARCHAR | สถานศึกษาเดิม |
| transfer_in_note |  | TEXT | หมายเหตุรับย้าย |
| last_edited_by |  | VARCHAR | ผู้แก้ล่าสุด |
| last_edited_at |  | TIMESTAMP | เวลาแก้ล่าสุด |
| prev_school_province |  | VARCHAR | จังหวัดโรงเรียนเดิม |
| prev_degree |  | VARCHAR | วุฒิที่จบ |
| gpax |  | NUMERIC | เกรดเฉลี่ยสะสม |
| extra_fields |  | JSONB | ช่องเพิ่มเติม (JSON) |

### ตารางที่ ก.10 student_address

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_address_id | PK | SERIAL | รหัสที่อยู่ |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |
| address_type |  | VARCHAR | ตามทะเบียน/ปัจจุบัน |
| house_code |  | VARCHAR | รหัสทะเบียนบ้าน |
| house_no |  | VARCHAR | บ้านเลขที่ |
| moo |  | VARCHAR | หมู่ |
| soi |  | VARCHAR | ซอย |
| street |  | VARCHAR | ถนน |
| sub_district_id | FK | INTEGER | ตำบล/แขวง (อำเภอ จังหวัด รหัสไปรษณีย์ ดูจาก SubDistricts) |
| phone_number |  | VARCHAR | เบอร์โทรของที่อยู่นี้ |

### ตารางที่ ก.11 student_health

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_health_id | PK | SERIAL | รหัสข้อมูลสุขภาพ |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |
| blood_type |  | VARCHAR | หมู่เลือด |
| weight |  | NUMERIC | น้ำหนัก (กก.) |
| height |  | NUMERIC | ส่วนสูง (ซม.) |
| chronic_disease |  | TEXT | โรคประจำตัว |
| drug_allergy |  | TEXT | แพ้ยา |
| food_allergy |  | TEXT | แพ้อาหาร |

### ตารางที่ ก.12 student_guardian

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_guardian_id | PK | SERIAL | รหัสผู้ปกครอง |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |
| role |  | VARCHAR | บิดา/มารดา/ผู้ปกครอง |
| relationship |  | VARCHAR | ความสัมพันธ์ |
| citizen_id |  | VARCHAR | เลขบัตรประชาชน |
| prefix |  | VARCHAR | คำนำหน้า |
| first_name_th |  | VARCHAR | ชื่อ |
| last_name_th |  | VARCHAR | นามสกุล |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |
| dob |  | DATE | วันเกิด |
| gender |  | VARCHAR | เพศ |
| email |  | VARCHAR | อีเมล |
| phone_number |  | VARCHAR | เบอร์โทร |
| ethnicity |  | VARCHAR | เชื้อชาติ |
| nationality |  | VARCHAR | สัญชาติ |
| religion |  | VARCHAR | ศาสนา |
| occupation |  | VARCHAR | อาชีพ |
| workplace |  | VARCHAR | สถานที่ทำงาน |
| monthly_income |  | NUMERIC | รายได้ต่อเดือน |
| address_same_as |  | VARCHAR | ที่อยู่เดียวกับใคร |
| is_primary_contact |  | BOOLEAN | ผู้ติดต่อหลัก |

### ตารางที่ ก.13 student_document

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_document_id | PK | SERIAL | รหัสเอกสาร |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |
| field_definition_id | FK | INTEGER | ชนิดเอกสาร (FieldDefinition) |
| file_path |  | VARCHAR | ที่เก็บไฟล์ |
| file_name |  | VARCHAR | ชื่อไฟล์ |
| mime_type |  | VARCHAR | ชนิดไฟล์ |
| file_size |  | INTEGER | ขนาดไฟล์ |
| uploaded_at |  | TIMESTAMP | เวลาที่อัปโหลด |
| verify_status |  | VARCHAR | ผลตรวจเอกสาร |
| verified_by |  | VARCHAR | ผู้ตรวจ |
| verified_at |  | TIMESTAMP | เวลาที่ตรวจ |
| reject_reason |  | TEXT | เหตุผลที่ไม่ผ่าน |

### ตารางที่ ก.14 student_status_history

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_status_history_id | PK | SERIAL | รหัสประวัติ |
| student_id | FK | INTEGER | เป็นของนักเรียนคนไหน |
| from_status |  | VARCHAR | สถานะเดิม |
| to_status |  | VARCHAR | สถานะใหม่ |
| changed_by |  | VARCHAR | ผู้เปลี่ยน |
| changed_at |  | TIMESTAMP | เวลาที่เปลี่ยน |
| note |  | TEXT | หมายเหตุ |

### ตารางที่ ก.15 student_class_history

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_class_history_id | PK | SERIAL | รหัสประวัติห้อง |
| student_id | FK | INTEGER | นักเรียนคนไหน |
| classroom_id | FK | INTEGER | อยู่ห้องเรียนไหน |
| class_no |  | INTEGER | เลขที่ในห้อง |
| start_date |  | DATE | เริ่มอยู่ห้องนี้ |
| end_date |  | DATE | ออกจากห้องนี้ |

### ตารางที่ ก.16 classroom

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| classroom_id | PK | SERIAL | รหัสห้องเรียน |
| academic_year | FK | INTEGER | ปีการศึกษา |
| education_level_id | FK | INTEGER | ระดับชั้น |
| room_no |  | INTEGER | เลขห้อง |
| study_program_id | FK | INTEGER | แผนการเรียนของห้อง |
| capacity |  | INTEGER | ความจุห้อง |
| school_room_id | FK | INTEGER | ใช้ห้องกายภาพไหน |

### ตารางที่ ก.17 classroom_homeroom_teacher

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| classroom_homeroom_teacher_id | PK | SERIAL | รหัสรายการ |
| classroom_id | FK | INTEGER | ห้องเรียนไหน |
| employee_id | FK | INTEGER | ครูคนไหน |
| academic_year | FK | INTEGER | ปีการศึกษา |

### ตารางที่ ก.18 school_data

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| school_data_id | PK | SERIAL | รหัสโรงเรียน |
| school_name_th |  | VARCHAR | ชื่อโรงเรียน (ไทย) |
| school_name_en |  | VARCHAR | ชื่อโรงเรียน (อังกฤษ) |
| house_no |  | VARCHAR | บ้านเลขที่ |
| moo |  | VARCHAR | หมู่ที่ |
| soi |  | VARCHAR | ซอย |
| street |  | VARCHAR | ถนน |
| sub_district_id | FK | INTEGER | ตำบล/แขวง |

### ตารางที่ ก.19 education_stage

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| education_stage_id | PK | SERIAL | รหัสช่วงชั้น |
| stage_code | UK | VARCHAR | รหัสย่อ เช่น LOWER_SECONDARY |
| stage_name_th |  | VARCHAR | ชื่อไทย เช่น มัธยมต้น |
| stage_name_en |  | VARCHAR | ชื่ออังกฤษ |
| display_order |  | INTEGER | ลำดับแสดง |
| is_active |  | BOOLEAN | เปิดรับช่วงชั้นนี้ไหม |

### ตารางที่ ก.20 education_level

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| education_level_id | PK | SERIAL | รหัสระดับชั้น |
| level_code | UK | VARCHAR | รหัสย่อ |
| level_name_th |  | VARCHAR | ชื่อไทย เช่น ม.1 |
| level_name_en |  | VARCHAR | ชื่ออังกฤษ |
| education_stage_id | FK | INTEGER | ช่วงชั้นของระดับนี้ |
| next_education_level_id | FK | INTEGER | ชั้นถัดไป ว่าง=จบ |

### ตารางที่ ก.21 academic_year

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| academic_year_id † | PK | SERIAL | รหัสปี |
| academic_year |  | INTEGER | ปี พ.ศ. |
| is_active |  | BOOLEAN | ใช้งานอยู่ |

### ตารางที่ ก.22 semester

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| semester_id | PK | SERIAL | รหัสภาคเรียน |
| academic_year | FK | INTEGER | ปีการศึกษา |
| semester_no | UK | INTEGER | ภาคที่ (1, 2) |
| start_date |  | DATE | วันเปิดภาค |
| end_date |  | DATE | วันปิดภาค |

### ตารางที่ ก.23 school_schedule

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| school_schedule_id | PK | SERIAL | รหัสชุดเวลาเรียน |
| semester_id | FK | INTEGER | ภาคเรียน |
| class_start_time |  | TIME | เวลาเริ่มเรียน |
| class_end_time |  | TIME | เวลาเลิกเรียน |
| gate_open_time |  | TIME | เวลาเปิดประตู |
| absent_time |  | TIME | เวลานับขาด |
| late_after_minutes |  | INTEGER | สายหลังกี่นาที |
| early_leave_before_minutes |  | INTEGER | กลับก่อนกี่นาที |
| study_days |  | VARCHAR | วันที่มีเรียน |

### ตารางที่ ก.24 school_calendar

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| school_calendar_id | PK | SERIAL | รหัสเหตุการณ์ |
| academic_year | FK | INTEGER | ปีการศึกษา (เก็บไว้ เพราะงานช่วงปิดภาคไม่อยู่ในภาคเรียนไหน) |
| event_name |  | VARCHAR | ชื่อเหตุการณ์ |
| event_start_date |  | DATE | วันเริ่ม |
| event_end_date |  | DATE | วันสิ้นสุด |
| event_type |  | VARCHAR | สอบ/กิจกรรม/วันหยุด |

### ตารางที่ ก.25 study_program

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| study_program_id | PK | SERIAL | รหัสแผนการเรียน |
| name |  | VARCHAR | ชื่อแผนการเรียน |
| education_stage_id | FK | INTEGER | ช่วงชั้นของแผน |
| is_active |  | BOOLEAN | เปิดใช้ไหม |
| note |  | TEXT | หมายเหตุ |

### ตารางที่ ก.26 school_room

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| school_room_id | PK | SERIAL | รหัสห้อง |
| name |  | VARCHAR | ชื่อห้อง |
| building_id | FK | INTEGER | อยู่อาคารไหน |
| floor |  | INTEGER | ชั้น |
| capacity |  | INTEGER | ความจุที่นั่ง |
| exam_capacity |  | INTEGER | ที่นั่งสอบ |
| is_exam_room |  | BOOLEAN | ใช้จัดสอบได้ไหม |
| exam_rows |  | INTEGER | แถวที่นั่งสอบ |
| exam_cols |  | INTEGER | คอลัมน์ที่นั่งสอบ |

### ตารางที่ ก.27 building

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| building_id | PK | SERIAL | รหัสอาคาร |
| building_no | UK | VARCHAR | เลขอาคาร |
| name |  | VARCHAR | ชื่ออาคาร |
| floor_count |  | INTEGER | จำนวนชั้น |
| is_active |  | BOOLEAN | ใช้งานอยู่ไหม |

### ตารางที่ ก.28 country

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| country_id | PK | SERIAL | รหัสประเทศ |
| country_name_th |  | VARCHAR | ชื่อประเทศ (ไทย) |
| country_name_en |  | VARCHAR | ชื่อประเทศ (อังกฤษ) |

### ตารางที่ ก.29 province

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| province_id | PK | SERIAL | รหัสจังหวัด |
| country_id | FK | INTEGER | ประเทศที่สังกัด |
| province_name_th |  | VARCHAR | ชื่อ (ไทย) |
| province_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |

### ตารางที่ ก.30 district

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| district_id | PK | SERIAL | รหัสอำเภอ/เขต |
| province_id | FK | INTEGER | จังหวัดที่สังกัด |
| district_name_th |  | VARCHAR | ชื่อ (ไทย) |
| district_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |

### ตารางที่ ก.31 sub_district

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| sub_district_id | PK | SERIAL | รหัสตำบล/แขวง |
| district_id | FK | INTEGER | อำเภอที่สังกัด |
| sub_district_name_th |  | VARCHAR | ชื่อ (ไทย) |
| sub_district_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| zip_code |  | VARCHAR | รหัสไปรษณีย์ |

### ตารางที่ ก.32 field_definition

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| field_definition_id | PK | SERIAL | รหัสช่องข้อมูล |
| form_type |  | VARCHAR | ฟอร์มสมัคร/นักเรียน |
| section_key |  | VARCHAR | หมวดข้อมูล |
| group_name |  | VARCHAR | กลุ่มย่อย |
| field_key |  | VARCHAR | รหัสช่อง |
| label_th |  | VARCHAR | ชื่อช่อง (ไทย) |
| label_en |  | VARCHAR | ชื่อช่อง (อังกฤษ) |
| field_no |  | VARCHAR | เลขกำกับช่อง |
| is_required |  | BOOLEAN | บังคับกรอกไหม |
| is_header |  | BOOLEAN | เป็นหัวข้อกลุ่ม |
| display_order |  | INTEGER | ลำดับแสดง |
| is_active |  | BOOLEAN | เปิดใช้ไหม |

### ตารางที่ ก.33 student_column_setting

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| student_column_setting_id | PK | SERIAL | รหัสคอลัมน์ |
| label_th |  | VARCHAR | ชื่อที่แสดง |
| field_key |  | VARCHAR | ฟิลด์ที่ดึงมาแสดง |
| is_visible |  | BOOLEAN | แสดงหรือซ่อน |
| is_primary |  | BOOLEAN | คอลัมน์หลัก |
| is_locked |  | BOOLEAN | คอลัมน์ระบบ ลบไม่ได้ |
| align |  | VARCHAR | การจัดชิด |
| display_order |  | INTEGER | ลำดับแสดง |

### ตารางที่ ก.34 email_template

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| template_key | PK | VARCHAR | รหัสแบบร่าง |
| label |  | VARCHAR | ชื่อแบบร่าง |
| subject |  | VARCHAR | หัวเรื่องอีเมล |
| body |  | TEXT | เนื้อหาอีเมล |

### ตารางที่ ก.35 system_setting

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| setting_key | PK | VARCHAR | ชื่อค่าตั้งค่า |
| value |  | TEXT | ค่าที่ตั้งไว้ |
| description |  | TEXT | คำอธิบาย |
| updated_at |  | TIMESTAMP | แก้ไขล่าสุด |

### ตารางที่ ก.36 activity_log

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| activity_log_id | PK | SERIAL | รหัสรายการ |
| occurred_at |  | TIMESTAMP | เวลาที่ทำ |
| action |  | VARCHAR | สิ่งที่ทำ |
| status |  | VARCHAR | ผลรายการ |
| user_name |  | VARCHAR | ผู้ทำรายการ |
| action_type |  | VARCHAR | ชนิดรายการ |
| target_type |  | VARCHAR | เป้าหมายชนิดไหน |
| target_id |  | VARCHAR | เป้าหมายตัวไหน |

### ตารางที่ ก.37 employee

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| employee_id | PK | SERIAL | รหัสบุคลากร |
| title_th |  | VARCHAR | คำนำหน้าชื่อ (ไทย) |
| title_en |  | VARCHAR | คำนำหน้า (อังกฤษ) |
| first_name_th |  | VARCHAR | ชื่อ (ไทย) |
| last_name_th |  | VARCHAR | นามสกุล (ไทย) |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |
| id_type |  | VARCHAR | ประเภทบัตร/พาสปอร์ต |
| id_number |  | VARCHAR | เลขบัตร/เลขพาสปอร์ต |
| dob |  | DATE | วันเกิด |
| gender |  | VARCHAR | เพศ: ชาย / หญิง |
| blood_group |  | VARCHAR | หมู่เลือด |
| nationality |  | VARCHAR | สัญชาติ |
| religion |  | VARCHAR | ศาสนา |
| phone_number |  | VARCHAR | เบอร์โทรศัพท์ |
| email |  | VARCHAR | อีเมล |
| role |  | VARCHAR | บทบาท: บุคลากร / ครู |
| is_completed |  | BOOLEAN | ข้อมูลที่กรอกมาครบไหม |

### ตารางที่ ก.38 education

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| education_id | PK | SERIAL | รหัสประวัติการศึกษา |
| employee_id | FK | INTEGER | บุคลากร |
| degree |  | VARCHAR | ระดับวุฒิการศึกษา |
| major |  | VARCHAR | สาขาวิชา/วิชาเอก |
| institution |  | VARCHAR | สถานศึกษา |
| graduate_year |  | INTEGER | ปีที่สำเร็จการศึกษา |
| gpa |  | NUMERIC | เกรดเฉลี่ยสะสม |

### ตารางที่ ก.39 royal_decoration

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| royal_decoration_id | PK | SERIAL | รหัสรายการ |
| employee_id | FK | INTEGER | บุคลากรผู้ได้รับ |
| decoration_class |  | VARCHAR | ชั้นเครื่องราชฯ |
| date_received |  | DATE | วันที่ได้รับ |
| year_received |  | INTEGER | ปีที่ได้รับ |
| gazette_reference |  | VARCHAR | อ้างอิงราชกิจจาฯ |

### ตารางที่ ก.40 license

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| license_id | PK | SERIAL | รหัสใบอนุญาต |
| employee_id | FK | INTEGER | บุคลากรผู้ถือ |
| license_type |  | VARCHAR | ประเภทใบอนุญาต |
| issue_date |  | DATE | วันที่ออก |
| expiry_date |  | DATE | วันที่หมดอายุ |

### ตารางที่ ก.41 toeic_score

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| toeic_score_id | PK | SERIAL | รหัสผลสอบ |
| employee_id | FK | INTEGER | บุคลากรผู้สอบ |
| score |  | INTEGER | คะแนนสอบ |
| expiry_date |  | DATE | วันที่คะแนนหมดอายุ |
| document |  | VARCHAR | ไฟล์หลักฐานผลสอบ |

### ตารางที่ ก.42 job_detail

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| job_detail_id | PK | SERIAL | รหัสข้อมูลทำงาน |
| employee_id | FK | INTEGER | บุคลากร |
| position_id | FK | INTEGER | ตำแหน่ง |
| department_id | FK | INTEGER | แผนก/กลุ่มสาระ |
| staff_type_id | FK | INTEGER | ประเภทบุคลากร |
| start_date |  | DATE | วันเริ่มงาน |
| salary |  | NUMERIC | เงินเดือน |
| work_status |  | VARCHAR | ทำงานอยู่/ออกแล้ว |

### ตารางที่ ก.43 training

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| training_id | PK | SERIAL | รหัสการอบรม |
| employee_id | FK | INTEGER | บุคลากรผู้เข้าอบรม |
| training_name |  | VARCHAR | ชื่อหลักสูตร/โครงการ |
| training_type |  | VARCHAR | ประเภทการอบรม |
| organizer |  | VARCHAR | หน่วยงานผู้จัด |
| start_date |  | DATE | วันที่เริ่ม |
| end_date |  | DATE | วันที่สิ้นสุด |
| hour |  | INTEGER | จำนวนชั่วโมง |
| location |  | VARCHAR | สถานที่จัด |
| country |  | VARCHAR | ประเทศที่จัด |
| province |  | VARCHAR | จังหวัดที่จัด |
| cost |  | NUMERIC | ค่าใช้จ่าย |

### ตารางที่ ก.44 family_member

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| family_member_id | PK | SERIAL | รหัสสมาชิกครอบครัว |
| employee_id | FK | INTEGER | บุคลากรเจ้าของ |
| title_th |  | VARCHAR | คำนำหน้าชื่อ (ไทย) |
| title_en |  | VARCHAR | คำนำหน้า (อังกฤษ) |
| first_name_th |  | VARCHAR | ชื่อ (ไทย) |
| last_name_th |  | VARCHAR | นามสกุล (ไทย) |
| first_name_en |  | VARCHAR | ชื่อ (อังกฤษ) |
| last_name_en |  | VARCHAR | นามสกุล (อังกฤษ) |
| phone_number |  | VARCHAR | เบอร์โทรศัพท์ |
| relationship |  | VARCHAR | ความสัมพันธ์ |
| dob |  | DATE | วันเกิด |
| marital_status |  | VARCHAR | สถานภาพสมรส |
| life_status |  | VARCHAR | สถานะการมีชีวิต |
| career |  | VARCHAR | อาชีพ |
| education_level |  | VARCHAR | วุฒิ (ข้อความ) |

### ตารางที่ ก.45 address

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| address_id | PK | SERIAL | รหัสที่อยู่ |
| employee_id | FK | INTEGER | บุคลากรเจ้าของ |
| house_no |  | VARCHAR | บ้านเลขที่ |
| moo |  | VARCHAR | หมู่ที่ |
| soi |  | VARCHAR | ซอย |
| street |  | VARCHAR | ถนน |
| sub_district_id | FK | INTEGER | ตำบล (ว่างได้) |
| country_id | FK | INTEGER | ประเทศของที่อยู่ |
| address_line |  | TEXT | ที่อยู่ต่างประเทศ |
| address_type |  | VARCHAR | ทะเบียนบ้าน/ปัจจุบัน |

### ตารางที่ ก.46 staff_type (บุคลากร)

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| staff_type_id | PK | SERIAL | รหัสประเภทบุคลากร |
| type_code | UK | VARCHAR | รหัสย่อ เช่น GOV HIRE MGT |
| name |  | VARCHAR | ชื่อประเภท |
| description |  | TEXT | คำอธิบาย |
| color |  | VARCHAR | สีที่ใช้แสดง |
| is_active |  | BOOLEAN | เปิดใช้ไหม |
| display_order |  | INTEGER | ลำดับแสดง |

### ตารางที่ ก.47 position

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| position_id | PK | SERIAL | รหัสตำแหน่ง |
| position_code | UK | VARCHAR | รหัสย่อ เช่น T0 T1 DIR |
| name |  | VARCHAR | ชื่อตำแหน่ง |
| is_active |  | BOOLEAN | เปิดใช้ไหม |
| display_order |  | INTEGER | ลำดับแสดง |

### ตารางที่ ก.48 position_staff_type

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| position_staff_type_id | PK | SERIAL | รหัสรายการ |
| position_id | FK | INTEGER | ตำแหน่งไหน |
| staff_type_id | FK | INTEGER | ประเภทบุคลากรไหน |
| (position_id, staff_type_id) | UK | — | คู่นี้ซ้ำไม่ได้ |

### ตารางที่ ก.49 department

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| department_id | PK | SERIAL | รหัสแผนก |
| department_code | UK | VARCHAR | รหัสย่อ เช่น TH MATH SCI |
| name |  | VARCHAR | ชื่อแผนก/กลุ่มสาระ |
| description |  | TEXT | คำอธิบาย |
| color |  | VARCHAR | สีที่ใช้แสดง |
| head_employee_id | FK | INTEGER | หัวหน้าแผนก (ว่างได้) |
| is_active |  | BOOLEAN | เปิดใช้ไหม |
| display_order |  | INTEGER | ลำดับแสดง |

### ตารางที่ ก.50 staff_work_time

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| staff_work_time_id | PK | SERIAL | รหัสตั้งค่า |
| work_start |  | TIME | เวลาเข้างาน |
| work_end |  | TIME | เวลาเลิกงาน |
| lunch_start |  | TIME | เริ่มพักเที่ยง |
| lunch_end |  | TIME | สิ้นสุดพักเที่ยง |
| ot_start |  | TIME | เริ่มนับโอที |
| late_after_minutes |  | INTEGER | สายหลังกี่นาที |
| early_out_before_minutes |  | INTEGER | กลับก่อนกี่นาที |
| workdays |  | VARCHAR | วันทำงาน เช่น mon,tue,wed,thu,fri |

### ตารางที่ ก.51 shift

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| shift_id | PK | SERIAL | รหัสกะ |
| name |  | VARCHAR | ชื่อกะ |
| start_time |  | TIME | เวลาเริ่ม |
| end_time |  | TIME | เวลาสิ้นสุด |

### ตารางที่ ก.52 app_user

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| user_id | PK | SERIAL | รหัสผู้ใช้ |
| employee_id | UK | INTEGER | เป็นบัญชีของบุคลากรคนไหน |
| access_role |  | VARCHAR | ผู้อำนวยการ/รองผู้อำนวยการ/ผู้ดูแลระบบ/ครู |
| is_active |  | BOOLEAN | ใช้งานอยู่ไหม |

### ตารางที่ ก.53 permission

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| permission_id | PK | SERIAL | รหัสสิทธิ์ |
| permission_key | UK | VARCHAR | view_dashboard / edit_settings ฯลฯ |
| label_th |  | VARCHAR | ชื่อสิทธิ์ที่แสดง |

### ตารางที่ ก.54 user_permission

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| user_permission_id | PK | SERIAL | รหัสรายการ |
| user_id | FK | INTEGER | ผู้ใช้คนไหน |
| permission_id | FK | INTEGER | ได้สิทธิ์ไหน |
| (user_id, permission_id) | UK | — | คู่นี้ซ้ำไม่ได้ |

### ตารางที่ ก.55 signatory

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| signatory_id | PK | SERIAL | รหัสผู้ลงนาม |
| employee_id | FK | INTEGER | เป็นบุคลากรคนไหน (ว่างได้) |
| prefix |  | VARCHAR | คำนำหน้าที่พิมพ์ |
| name |  | VARCHAR | ชื่อที่พิมพ์ |
| position |  | VARCHAR | ตำแหน่งที่พิมพ์ |
| display_order |  | INTEGER | ลำดับ |
| is_active |  | BOOLEAN | ใช้งานอยู่ไหม |

### ตารางที่ ก.56 doc_signatory

| Column Name | Key | Type | Description |
| --- | --- | --- | --- |
| doc_signatory_id | PK | SERIAL | รหัสรายการ |
| signatory_id | FK | INTEGER | ผู้ลงนามคนไหน |
| doc_type |  | VARCHAR | ชนิดเอกสาร |
| (doc_type, signatory_id) | UK | — | คู่นี้ซ้ำไม่ได้ |

---

† = ไม่มีชื่อนี้ในแท็บ v3 (แปลงชื่อตรง ๆ) · ทั้งเล่มมี 1 คอลัมน์
