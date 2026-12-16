# Data Dictionary ทีม A · schema `academic` (ระบบงานวิชาการ) — ฉบับเต็ม

**อัปเดตล่าสุด:** 2026-12-15 · ต้นทาง: `materials/raw/erd/from-team-a/data-dict-academic.md` บันทึกล่าสุด 2026-12-13 23:17

> **ฉบับเต็ม** · ทุกตาราง ทุกคอลัมน์ของทีม A จัดรูปแบบเดียวกับไฟล์ทีม B · ดูไวแค่ส่วนที่อ้างเรา → `data-dict-team-a-short.md`
> สร้างด้วย `materials/tools/erd-overview/build_team_dicts.py` · **ห้ามแก้มือ** · ทีมนี้แก้ตาราง → ส่งไฟล์ใหม่มาที่ `materials/raw/erd/from-team-a/` แล้วรันสคริปต์ (ดู `README.md`)
> ช่องที่ชี้ตารางของเรา (registry) ทำตัวหนา

ทีม A มี 50 ตาราง · 444 แถว (รวมแถวข้อบังคับ UK/CHECK)

## 1. รายชื่อตาราง

| # | ตาราง | กลุ่ม | คำอธิบาย |
|---|---|---|---|
| 1 | `learning_area` | ข้อมูลหลัก | กลุ่มสาระการเรียนรู้ |
| 2 | `teacher_learning_area` | ข้อมูลหลัก | ครูสังกัดกลุ่มสาระ |
| 3 | `semester_setting` | ข้อมูลหลัก | ค่าตั้งค่างานวิชาการของภาคเรียน |
| 4 | `subject` | หลักสูตร | รายวิชา |
| 5 | `subject_grade_level` | หลักสูตร | ระดับชั้นที่เปิดรายวิชา |
| 6 | `subject_score_component` | หลักสูตร | โครงสร้างคะแนนตั้งต้นของรายวิชา |
| 7 | `indicator` | หลักสูตร | ตัวชี้วัด / ผลการเรียนรู้ |
| 8 | `curriculum` | หลักสูตร | หลักสูตรสถานศึกษา |
| 9 | `curriculum_credit_requirement` | หลักสูตร | หน่วยกิตขั้นต่ำตามหลักสูตร |
| 10 | `study_plan` | หลักสูตร | แผนการเรียน |
| 11 | `study_plan_subject` | หลักสูตร | รายวิชาในแผน |
| 12 | `class_subject` | หลักสูตร | ห้องเรียนที่สอน (รายวิชา × ห้อง × ภาคเรียน) |
| 13 | `class_subject_teacher` | หลักสูตร | ครูผู้สอนของห้องเรียนที่สอน |
| 14 | `teaching_group` | หลักสูตร | ชุมนุม |
| 15 | `student_enrollment` | หลักสูตร | สมาชิกชุมนุม |
| 16 | `assessment_category` | บันทึกคะแนน | หมวดคะแนนของห้องเรียนที่สอน |
| 17 | `assessment_item` | บันทึกคะแนน | องค์ประกอบคะแนน (คอลัมน์ในตารางกรอกคะแนน) |
| 18 | `assessment_item_indicator` | บันทึกคะแนน | องค์ประกอบคะแนน × ตัวชี้วัด |
| 19 | `student_score` | บันทึกคะแนน | คะแนนรายช่อง |
| 20 | `trait_item` | บันทึกคะแนน | รายการประเมินอ่าน คิดวิเคราะห์ และเขียน |
| 21 | `student_trait_score` | บันทึกคะแนน | ผลประเมินอ่าน คิดวิเคราะห์ และเขียนรายข้อ |
| 22 | `grading_policy` | บันทึกคะแนน | ชุดเกณฑ์การตัดสินผล |
| 23 | `grade_scale` | บันทึกคะแนน | ช่วงคะแนนของแต่ละระดับผลการเรียน |
| 24 | `student_subject_result` | บันทึกคะแนน | ผลการเรียนรายวิชา |
| 25 | `remedial_attempt` | บันทึกคะแนน | การสอบซ่อม |
| 26 | `activity_result` | บันทึกคะแนน | ผลชุมนุม (ผ / มผ) |
| 27 | `grade_submission` | บันทึกคะแนน | รอบการตรวจ |
| 28 | `review_note` | บันทึกคะแนน | หมุดข้อสังเกต |
| 29 | `unlock_request` | บันทึกคะแนน | คำขอปลดล็อก |
| 30 | `grade_change_log` | บันทึกคะแนน | ประวัติการแก้ไข |
| 31 | `teacher_subject` | ตารางสอน | วิชาที่ครูสอนได้ |
| 32 | `timetable_version` | ตารางสอน | ฉบับตารางสอน |
| 33 | `time_structure` | ตารางสอน | โครงสร้างเวลาของช่วงชั้น |
| 34 | `time_structure_grade_level` | ตารางสอน | ระดับชั้นในช่วงชั้น |
| 35 | `period` | ตารางสอน | คาบและช่วงพัก |
| 36 | `locked_activity` | ตารางสอน | กิจกรรมล็อกเวลา |
| 37 | `locked_activity_teacher` | ตารางสอน | ครูที่ต้องเข้าร่วมกิจกรรม |
| 38 | `teacher_condition` | ตารางสอน | เงื่อนไขรายครู |
| 39 | `subject_condition` | ตารางสอน | เงื่อนไขรายวิชา |
| 40 | `subject_forbidden_slot` | ตารางสอน | เวลาที่ห้ามจัดวิชา |
| 41 | `room_unavailability` | ตารางสอน | ช่วงที่ห้องไม่พร้อมใช้ |
| 42 | `timetable_entry` | ตารางสอน | คาบในตารางสอน |
| 43 | `timetable_entry_teacher` | ตารางสอน | ครูของคาบ |
| 44 | `teacher_unavailability` | ตารางสอน | เวลาไม่ว่างของครู |
| 45 | `schedule_change_request` | ตารางสอน | คำร้องขอเปลี่ยนการจัด |
| 46 | `timetable_history` | ตารางสอน | ประวัติการเปลี่ยนแปลง |
| 47 | `notification` | ตารางสอน | การแจ้งเตือน |
| 48 | `attendance_session` | เช็คชื่อ | คาบที่เช็คชื่อแล้ว |
| 49 | `attendance_record` | เช็คชื่อ | สถานะการเข้าเรียนของนักเรียนในคาบ |
| 50 | `ms_waiver` | เช็คชื่อ | การปลด มส |

## 2. พจนานุกรมข้อมูล

### ข้อมูลหลัก

#### 1. learning_area

กลุ่มสาระการเรียนรู้

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| learning_area_id | PK | INTEGER | N | รหัส |
| area_code | UK | VARCHAR(10) | N | รหัสย่อ เช่น `TH`, `MA`, `SC` |
| area_name | UK | VARCHAR(100) | N | `ภาษาไทย`, `คณิตศาสตร์`, `วิทยาศาสตร์และเทคโนโลยี`, … |
| area_type |  | VARCHAR(20) | N | `learning_area` 8 กลุ่มสาระ · `activity` กิจกรรมพัฒนาผู้เรียน |
| sequence |  | SMALLINT | N | ลำดับการแสดงผล |
|  | CHECK (`area_type IN ('learning_area', 'activity')`) |  |  |  |

#### 2. teacher_learning_area

ครูสังกัดกลุ่มสาระ

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| teacher_learning_area_id | PK | INTEGER | N | รหัส |
| employee_id | **FK → registry.employee** | INTEGER | N | ครู |
| learning_area_id | FK → learning_area | INTEGER | N | กลุ่มสาระที่สังกัด |
| is_head |  | BOOLEAN | N | เป็นหัวหน้ากลุ่มสาระหรือไม่ ค่าเริ่มต้น `false` |
|  | UK (`employee_id`, `learning_area_id`) |  |  | ครูคนเดียวสังกัดได้หลายกลุ่มสาระ แต่ไม่ซ้ำกลุ่มเดิม |
|  | UK (`learning_area_id`) WHERE `is_head` |  |  | กลุ่มสาระหนึ่งมีหัวหน้าได้คนเดียว |

#### 3. semester_setting

ค่าตั้งค่างานวิชาการของภาคเรียน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| semester_id | **PK, FK → registry.semester** | INTEGER | N | ภาคเรียน (1:1) |
| grade_submission_deadline |  | DATE | Y | กำหนดส่งผลการเรียน (ใช้ใน grading) |
| remedial_deadline |  | DATE | Y | กำหนดสอบซ่อมของภาค หน้าภาพรวมของรายงานใช้นับ "สอบซ่อมเกินกำหนด" |
| unavailability_deadline |  | DATE | Y | วันปิดรับเวลาไม่ว่างของครู (ใช้ในขอบเขต 3) |

### หลักสูตร

#### 4. subject

รายวิชา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| subject_id | PK | INTEGER | N | รหัส |
| subject_code | UK | VARCHAR(10) | N | รหัสวิชาตามหลักการกำหนดรหัส เช่น `ค22101` |
| name_th |  | VARCHAR(150) | N | ชื่อวิชาภาษาไทย เช่น `คณิตศาสตร์พื้นฐาน 3` |
| name_en |  | VARCHAR(150) | Y | ชื่อวิชาภาษาอังกฤษ (ใช้ในรายงานภาษาอังกฤษ) |
| short_name |  | VARCHAR(50) | Y | ชื่อย่อที่แสดงในช่องตารางสอนและรายงาน |
| learning_area_id | FK → learning_area | INTEGER | N | กลุ่มสาระ |
| subject_type |  | VARCHAR(20) | N | `basic` พื้นฐาน · `additional` เพิ่มเติม · `activity` กิจกรรมพัฒนาผู้เรียน (ผ / มผ) · `no_result` ไม่มีผลการเรียน |
| credit |  | NUMERIC(3,1) | N | หน่วยกิต `0` สำหรับกิจกรรม |
| hours_per_week |  | SMALLINT | N | ชั่วโมงต่อสัปดาห์ (ชั่วโมงต่อปี = × 20 คำนวณเอง ไม่เก็บ) |
| semester_no |  | SMALLINT | Y | ภาคเรียนที่ออกแบบให้เรียน `1` / `2` · NULL = เรียนได้ทั้งสองภาค เช่น กิจกรรม |
| pass_percent |  | NUMERIC(5,2) | Y | เกณฑ์ผ่านรายวิชา (%) · NULL สำหรับวิชาที่ไม่มีคะแนน |
| status |  | VARCHAR(20) | N | `active` · `inactive` (เลิกใช้ ไม่ลบ เพราะผลการเรียนเก่าอ้างถึง) |
|  | CHECK (`subject_type IN ('basic', 'additional', 'activity', 'no_result')`) |  |  |  |
|  | CHECK (`credit >= 0`) · CHECK (`hours_per_week > 0`) · CHECK (`semester_no IN (1, 2)`) |  |  |  |
|  | CHECK (`subject_type IN ('basic', 'additional') OR (credit = 0 AND pass_percent IS NULL)`) |  |  | กิจกรรมไม่มีหน่วยกิตและเกณฑ์คะแนน |

#### 5. subject_grade_level

ระดับชั้นที่เปิดรายวิชา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| subject_id | PK, FK → subject | INTEGER | N | รายวิชา |
| education_level_id | **PK, FK → registry.education_level** | INTEGER | N | ระดับชั้น |

#### 6. subject_score_component

โครงสร้างคะแนนตั้งต้นของรายวิชา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| subject_score_component_id | PK | INTEGER | N | รหัส |
| subject_id | FK → subject | INTEGER | N | รายวิชา |
| component_name |  | VARCHAR(100) | N | เช่น `เก็บระหว่างเรียน`, `สอบกลางภาค` |
| component_type |  | VARCHAR(20) | N | `collect` คะแนนเก็บ · `midterm` กลางภาค · `final` ปลายภาค (รายงานสอบซ่อมแยกตามประเภทนี้) |
| full_score |  | NUMERIC(5,2) | N | คะแนนเต็ม = สัดส่วนในคะแนนรวม 100 |
| min_score |  | NUMERIC(5,2) | Y | คะแนนขั้นต่ำขององค์ประกอบนี้ |
| sequence |  | SMALLINT | N | ลำดับ |
|  | UK (subject_id, sequence) |  |  |  |
|  | CHECK (`full_score > 0`) · CHECK (`min_score BETWEEN 0 AND full_score`) |  |  |  |
|  | CHECK (`component_type IN ('collect', 'midterm', 'final')`) |  |  |  |

#### 7. indicator

ตัวชี้วัด / ผลการเรียนรู้

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| indicator_id | PK | INTEGER | N | รหัส |
| subject_id | FK → subject | INTEGER | N | รายวิชา |
| indicator_code |  | VARCHAR(30) | N | เช่น `ค 1.1 ม.2/1` หรือ `ผลการเรียนรู้ข้อ 1` |
| description |  | TEXT | N | รายละเอียด |
| sequence |  | SMALLINT | N | ลำดับ |
|  | UK (subject_id, indicator_code) |  |  |  |

#### 8. curriculum

หลักสูตรสถานศึกษา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| curriculum_id | PK | INTEGER | N | รหัส |
| curriculum_name |  | VARCHAR(200) | N | เช่น `หลักสูตรสถานศึกษา ระดับมัธยมศึกษาตอนต้น` |
| start_year | **FK → registry.academic_year** | INTEGER | N | ปีการศึกษาที่เริ่มใช้ |
| education_stage_id | **FK → registry.education_stage** | INTEGER | N | ม.ต้น / ม.ปลาย (เดิมคอลัมน์ `education_level` ค่า `lower_secondary` · `upper_secondary`) |
| status |  | VARCHAR(20) | N | `draft` ฉบับร่าง · `active` ใช้งานอยู่ · `inactive` ปิดใช้งาน |
| published_at |  | TIMESTAMPTZ | Y | เวลาที่ประกาศใช้ |
| published_by | **FK → registry.app_user** | INTEGER | Y | ผู้ประกาศใช้ |
| updated_by | **FK → registry.app_user** | INTEGER | Y | ผู้แก้ไขล่าสุด (หน้ารายการหลักสูตรแสดง "แก้ไขล่าสุดโดย") |
|  | UNIQUE INDEX (education_stage_id) WHERE status = 'active' |  |  | ใช้งานได้หลักสูตรเดียวต่อระดับ |
|  | CHECK (`status IN ('draft', 'active', 'inactive')`) |  |  |  |
|  | CHECK (`status = 'draft' OR published_at IS NOT NULL`) |  |  |  |

#### 9. curriculum_credit_requirement

หน่วยกิตขั้นต่ำตามหลักสูตร

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| curriculum_credit_requirement_id | PK | INTEGER | N | รหัส |
| curriculum_id | FK → curriculum | INTEGER | N | หลักสูตร |
| learning_area_id | FK → learning_area | INTEGER | N | กลุ่มสาระ |
| subject_type |  | VARCHAR(20) | N | `basic` · `additional` (ค่าชุดเดียวกับ `subject.subject_type`) |
| required_credits |  | NUMERIC(4,1) | N | หน่วยกิตขั้นต่ำตลอดหลักสูตร |
|  | UK (curriculum_id, learning_area_id, subject_type) |  |  |  |
|  | CHECK (`required_credits >= 0`) · CHECK (`subject_type IN ('basic', 'additional')`) |  |  |  |

#### 10. study_plan

แผนการเรียน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| study_plan_id | PK | INTEGER | N | รหัส |
| curriculum_id | FK → curriculum | INTEGER | N | หลักสูตร |
| education_level_id | **FK → registry.education_level** | INTEGER | N | ระดับชั้น |
| study_program_id | **FK → registry.study_program** | INTEGER | N | ประเภทแผนของ B ที่แผนนี้ตรงกับ |
| plan_name |  | VARCHAR(150) | N | เช่น `ห้องเรียนปกติ`, `แผนการเรียนวิทยาศาสตร์-คณิตศาสตร์` |
| sequence |  | SMALLINT | N | ลำดับในระดับชั้น |
|  | UK (curriculum_id, education_level_id, plan_name) |  |  |  |
|  | UK (curriculum_id, education_level_id, study_program_id) |  |  | ห้องหาแผนของตัวเองได้แผนเดียว |

#### 11. study_plan_subject

รายวิชาในแผน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| study_plan_subject_id | PK | INTEGER | N | รหัส |
| study_plan_id | FK → study_plan | INTEGER | N | แผน |
| subject_id | FK → subject | INTEGER | N | รายวิชา |
| semester_no |  | SMALLINT | N | ภาคที่เรียนในแผนนี้ `1` / `2` (หน้าหลักสูตรย้ายภาคได้ จึงไม่ใช้ค่าจาก `subject`) |
| is_open |  | BOOLEAN | N | เปิดสอน · `false` = อยู่ในแผนแต่ภาคนี้ไม่เปิด (ปุ่มเปิด / ปิดสถานะวิชา) |
|  | UK (study_plan_id, subject_id, semester_no) |  |  |  |
|  | CHECK (`semester_no IN (1, 2)`) |  |  |  |

#### 12. class_subject

ห้องเรียนที่สอน (รายวิชา × ห้อง × ภาคเรียน)

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| class_subject_id | PK | INTEGER | N | รหัส |
| study_plan_subject_id | FK → study_plan_subject | INTEGER | N | รายวิชาในแผน (ได้ทั้งรายวิชาและแผน) |
| classroom_id | **FK → registry.classroom** | INTEGER | N | ห้อง |
| semester_id | **FK → registry.semester** | INTEGER | N | ภาคเรียน |
|  | UK (study_plan_subject_id, classroom_id, semester_id) |  |  |  |
|  | UK (class_subject_id, classroom_id) |  |  | ให้ `timetable_entry` (ขอบเขต 3) อ้างแบบ composite FK |

#### 13. class_subject_teacher

ครูผู้สอนของห้องเรียนที่สอน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| class_subject_teacher_id | PK | INTEGER | N | รหัส |
| class_subject_id | FK → class_subject | INTEGER | N | ห้องเรียนที่สอน |
| employee_id | **FK → registry.employee** | INTEGER | N | ครู |
| is_primary |  | BOOLEAN | N | ครูหลัก (ผู้ส่งผลการเรียนและขอปลดล็อก) · ครูคนอื่นในห้องเดียวกัน = ครูร่วมสอน (กรอกคะแนนได้) |
|  | UK (class_subject_id, employee_id) |  |  |  |
|  | UNIQUE INDEX (class_subject_id) WHERE is_primary |  |  | มีครูหลักได้คนเดียว |

#### 14. teaching_group

ชุมนุม

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| teaching_group_id | PK | INTEGER | N | รหัส |
| semester_id | **FK → registry.semester** | INTEGER | N | ภาคเรียน |
| subject_id | FK → subject | INTEGER | Y | รายวิชากิจกรรมที่ชุมนุมนี้นับเป็น เช่น `ก22903 ชุมนุม` (ใช้ออกรายงานและระเบียนสะสม) |
| advisor_id | **FK → registry.employee** | INTEGER | N | ครูที่ปรึกษา |
| group_name |  | VARCHAR(100) | N | ชื่อชุมนุม |
| group_type |  | VARCHAR(20) | N | `club` ชุมนุม · `scout` ลูกเสือ-เนตรนารี · `social_service` เพื่อสังคมและสาธารณประโยชน์ |
| capacity |  | SMALLINT | Y | จำนวนรับ |
|  | CHECK (`group_type IN ('club', 'scout', 'social_service')`) · CHECK (`capacity > 0`) |  |  |  |

#### 15. student_enrollment

สมาชิกชุมนุม

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| enrollment_id | PK | INTEGER | N | รหัส |
| teaching_group_id | FK → teaching_group | INTEGER | N | ชุมนุม |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน |
| enrollment_status |  | VARCHAR(20) | N | `enrolled` · `withdrawn` |
| enrolled_at |  | TIMESTAMPTZ | N | เวลาสมัคร |
|  | UK (teaching_group_id, student_id) |  |  |  |
|  | CHECK (`enrollment_status IN ('enrolled', 'withdrawn')`) |  |  |  |

### บันทึกคะแนน

#### 16. assessment_category

หมวดคะแนนของห้องเรียนที่สอน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| assessment_category_id | PK | INTEGER | N | รหัส |
| class_subject_id | FK → class_subject | INTEGER | N | ห้องเรียนที่สอน |
| subject_score_component_id | FK → subject_score_component | INTEGER | Y | คัดลอกมาจากโครงสร้างตั้งต้นของรายวิชาข้อใด · NULL = ครูเพิ่มเอง |
| category_name |  | VARCHAR(100) | N | ชื่อหมวด |
| category_type |  | VARCHAR(20) | N | `collect` คะแนนเก็บ · `midterm` กลางภาค · `final` ปลายภาค |
| weight_percent |  | NUMERIC(5,2) | N | สัดส่วนของหมวด **ทุกหมวดรวมกันต้องเท่ากับ 100** |
| min_score |  | NUMERIC(5,2) | Y | คะแนนขั้นต่ำของหมวด (คัดลอกจากรายวิชา) |
| sequence |  | SMALLINT | N | ลำดับ |
|  | UK (class_subject_id, sequence) |  |  |  |
|  | CHECK (`weight_percent > 0`) · CHECK (`min_score BETWEEN 0 AND weight_percent`) |  |  |  |
|  | CHECK (`category_type IN ('collect', 'midterm', 'final')`) |  |  |  |

#### 17. assessment_item

องค์ประกอบคะแนน (คอลัมน์ในตารางกรอกคะแนน)

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| assessment_item_id | PK | INTEGER | N | รหัส |
| assessment_category_id | FK → assessment_category | INTEGER | N | หมวด |
| item_name |  | VARCHAR(100) | N | เช่น `ทดสอบย่อย 1` |
| max_score |  | NUMERIC(5,2) | N | คะแนนดิบเต็ม |
| weight_percent |  | NUMERIC(5,2) | N | สัดส่วนในคะแนนรวม 100 · **ผลรวมในหมวดต้องเท่ากับ weight ของหมวด** |
| assessment_date |  | DATE | Y | วันที่ประเมิน |
| sequence |  | SMALLINT | N | ลำดับคอลัมน์ |
| created_by | **FK → registry.app_user** | INTEGER | N | ผู้สร้าง |
|  | UK (assessment_category_id, sequence) |  |  |  |
|  | CHECK (`max_score > 0`) · CHECK (`weight_percent > 0`) |  |  |  |

#### 18. assessment_item_indicator

องค์ประกอบคะแนน × ตัวชี้วัด

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| assessment_item_id | PK, FK → assessment_item | INTEGER | N | องค์ประกอบ |
| indicator_id | PK, FK → indicator | INTEGER | N | ตัวชี้วัด (ต้องเป็นของรายวิชาเดียวกัน) |

#### 19. student_score

คะแนนรายช่อง

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| student_score_id | PK | BIGINT | N | รหัส (BIGINT เพราะเป็นตารางที่ใหญ่ที่สุด: นักเรียน × องค์ประกอบ × ทุกห้อง × ทุกภาค) |
| assessment_item_id | FK → assessment_item | INTEGER | N | องค์ประกอบ |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน |
| score |  | NUMERIC(5,2) | Y | 0 ถึง `max_score` · NULL เมื่อสถานะไม่ใช่ `scored` |
| score_status |  | VARCHAR(20) | N | `scored` · `pending_work` **ร** รอส่งงาน · `absent` **ข** ขาดสอบ |
| updated_by | **FK → registry.app_user** | INTEGER | N | ผู้บันทึกล่าสุด (ครูหลักหรือครูร่วมสอน) |
| updated_at |  | TIMESTAMPTZ | N | บันทึกล่าสุด |
|  | UK (assessment_item_id, student_id) |  |  |  |
|  | CHECK (`(score_status = 'scored') = (score IS NOT NULL)`) |  |  |  |
|  | CHECK (`score >= 0`) |  |  |  |
|  | CHECK (`score_status IN ('scored', 'pending_work', 'absent')`) |  |  |  |

#### 20. trait_item

รายการประเมินอ่าน คิดวิเคราะห์ และเขียน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| trait_item_id | PK | SMALLINT | N | รหัส (ข้อมูลตั้งต้น) |
| trait_type |  | VARCHAR(30) | N | `reading_thinking` อ่าน คิดวิเคราะห์ และเขียน (5 ด้าน) · เก็บคอลัมน์ไว้รองรับสมรรถนะสำคัญ (`competency`) ถ้าต้องเพิ่มภายหลัง |
| item_no |  | SMALLINT | N | ข้อที่ |
| item_name |  | VARCHAR(200) | N | เช่น `การอ่าน` |
| is_active |  | BOOLEAN | N | ใช้งานอยู่ |
|  | UK (trait_type, item_no) |  |  |  |
|  | CHECK (`trait_type IN ('reading_thinking')`) |  |  |  |

#### 21. student_trait_score

ผลประเมินอ่าน คิดวิเคราะห์ และเขียนรายข้อ

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| student_trait_score_id | PK | BIGINT | N | รหัส |
| class_subject_id | FK → class_subject | INTEGER | N | ห้องเรียนที่สอน |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน |
| trait_item_id | FK → trait_item | SMALLINT | N | ข้อที่ประเมิน |
| level |  | SMALLINT | N | `3` ดีเยี่ยม · `2` ดี · `1` ผ่าน · `0` ไม่ผ่าน |
| updated_by | **FK → registry.app_user** | INTEGER | N | ผู้บันทึก |
| updated_at |  | TIMESTAMPTZ | N | บันทึกล่าสุด |
|  | UK (class_subject_id, student_id, trait_item_id) |  |  |  |
|  | CHECK (`level BETWEEN 0 AND 3`) |  |  |  |

#### 22. grading_policy

ชุดเกณฑ์การตัดสินผล

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| grading_policy_id | PK | INTEGER | N | รหัส |
| academic_year | **FK → registry.academic_year** | INTEGER | N | ปีการศึกษาที่เริ่มใช้ (ใช้ต่อไปจนมีชุดใหม่) |
| education_stage_id | **FK → registry.education_stage** | INTEGER | N | ม.ต้น / ม.ปลาย (เดิม `education_level` ค่า `lower_secondary` · `upper_secondary`) |
| min_attendance_percent |  | NUMERIC(5,2) | N | เวลาเรียนขั้นต่ำของวิชาหลัก ค่าเริ่มต้น `80` (ต่ำกว่านี้ = มส) |
| activity_min_attendance_percent |  | NUMERIC(5,2) | N | เวลาเข้าร่วมขั้นต่ำของชุมนุม ค่าเริ่มต้น `80` (ต่ำกว่านี้ระบบเสนอ มผ) |
| remedial_pass_score |  | NUMERIC(5,2) | N | คะแนนผ่านสอบซ่อม (%) ค่าเริ่มต้น `50` |
| remedial_max_grade |  | NUMERIC(2,1) | N | ระดับสูงสุดหลังสอบซ่อม ค่าเริ่มต้น `1.0` |
| rounding_method |  | VARCHAR(20) | N | `round_half_up` · `floor` วิธีปัดคะแนนรวมก่อนเทียบช่วง |
| created_by | **FK → registry.app_user** | INTEGER | N | ผู้กำหนด |
|  | UK (academic_year, education_stage_id) |  |  |  |
|  | CHECK ร้อยละทุกตัวอยู่ระหว่าง 0–100 · CHECK (`rounding_method IN ('round_half_up', 'floor')`) |  |  |  |

#### 23. grade_scale

ช่วงคะแนนของแต่ละระดับผลการเรียน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| grade_scale_id | PK | INTEGER | N | รหัส |
| grading_policy_id | FK → grading_policy | INTEGER | N | ชุดเกณฑ์ |
| grade_value |  | NUMERIC(2,1) | N | `4`, `3.5`, … `0` |
| grade_label |  | VARCHAR(50) | N | เช่น `ผลการเรียนดีเยี่ยม` |
| min_score |  | NUMERIC(5,2) | N | คะแนนต่ำสุดของช่วง |
| max_score |  | NUMERIC(5,2) | N | คะแนนสูงสุดของช่วง |
|  | UK (grading_policy_id, grade_value) |  |  |  |
|  | EXCLUDE USING gist (grading_policy_id WITH =, numrange(min_score, max_score, '[]') WITH &&) |  |  | ช่วงคะแนนในชุดเดียวกันห้ามทับกัน (ต้องเปิด extension `btree_gist`) |
|  | CHECK (`min_score <= max_score`) |  |  |  |

#### 24. student_subject_result

ผลการเรียนรายวิชา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| student_subject_result_id | PK | INTEGER | N | รหัส |
| class_subject_id | FK → class_subject | INTEGER | N | ห้องเรียนที่สอน |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน |
| attendance_percent |  | NUMERIC(5,2) | Y | เวลาเรียน (%) คำนวณจากการเช็คชื่อ (ขอบเขต 4) เก็บเป็น snapshot ตอนส่งผล |
| total_score |  | NUMERIC(5,2) | Y | คะแนนรวม 0–100 |
| grade_result |  | VARCHAR(5) | Y | `4` … `0`, `ร`, `มส` · NULL = ยังคำนวณไม่ได้ |
| grade_scale_id | FK → grade_scale | INTEGER | Y | ระดับที่ตรงกับคะแนน · NULL เมื่อได้ ร / มส |
| result_status |  | VARCHAR(20) | N | `incomplete` คะแนนยังไม่ครบ · `pass` ผ่าน · `remedial` ได้ 0 รอสอบซ่อม · `remedial_pass` ผ่านหลังสอบซ่อม · `pending` ร · `no_exam_right` มส |
| reading_level |  | SMALLINT | Y | สรุปอ่าน คิดวิเคราะห์ และเขียน 0–3 |
| calculated_at |  | TIMESTAMPTZ | N | เวลาคำนวณล่าสุด |
|  | UK (class_subject_id, student_id) |  |  |  |
|  | CHECK (`result_status IN ('incomplete', 'pass', 'remedial', 'remedial_pass', 'pending', 'no_exam_right')`) |  |  |  |
|  | CHECK (`reading_level BETWEEN 0 AND 3`) |  |  |  |

#### 25. remedial_attempt

การสอบซ่อม

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| remedial_attempt_id | PK | INTEGER | N | รหัส |
| student_subject_result_id | FK → student_subject_result | INTEGER | N | ผลการเรียนที่สอบซ่อม |
| assessment_category_id | FK → assessment_category | INTEGER | Y | ซ่อมเฉพาะหมวด เช่น สอบกลางภาคที่ขาดสอบ · NULL = สอบซ่อมทั้งรายวิชา (ได้ 0) |
| attempt_no |  | SMALLINT | N | ครั้งที่ |
| score |  | NUMERIC(5,2) | Y | คะแนนที่ได้ (%) · NULL = ยังไม่ได้สอบ |
| outcome |  | VARCHAR(20) | N | `scheduled` รอสอบซ่อม · `passed` ผ่าน · `failed` ไม่ผ่าน · `follow_up` ติดตามงาน |
| recorded_by | **FK → registry.app_user** | INTEGER | Y | ผู้บันทึกผล |
| recorded_at |  | TIMESTAMPTZ | Y | เวลาบันทึกผล |
|  | UK (student_subject_result_id, assessment_category_id, attempt_no) |  |  |  |
|  | CHECK (`outcome IN ('scheduled', 'passed', 'failed', 'follow_up')`) |  |  |  |
|  | CHECK (`outcome = 'scheduled' OR recorded_at IS NOT NULL`) |  |  |  |

#### 26. activity_result

ผลชุมนุม (ผ / มผ)

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| activity_result_id | PK | INTEGER | N | รหัส |
| teaching_group_id | FK → teaching_group | INTEGER | N | ชุมนุม |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน (ต้องเป็นสมาชิกใน `student_enrollment`) |
| attendance_percent |  | NUMERIC(5,2) | Y | เวลาเข้าร่วม (%) ครูที่ปรึกษากรอกเอง เพราะชุมนุมไม่เช็คชื่อรายคาบ (ตัดสินแล้ว 2026-11-03) |
| result |  | VARCHAR(10) | Y | `pass` **ผ** · `fail` **มผ** · NULL = ยังไม่ประเมิน (ครูเป็นผู้เลือก) |
| remark |  | TEXT | Y | เช่น เหตุผลที่ให้ มผ ทั้งที่เวลาเข้าร่วมครบ |
| updated_by | **FK → registry.app_user** | INTEGER | N | ผู้บันทึก |
| updated_at |  | TIMESTAMPTZ | N | บันทึกล่าสุด |
|  | UK (teaching_group_id, student_id) |  |  |  |
|  | CHECK (`result IN ('pass', 'fail')`) |  |  |  |

#### 27. grade_submission

รอบการตรวจ

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| grade_submission_id | PK | INTEGER | N | รหัส |
| class_subject_id | FK → class_subject | INTEGER | Y | หน่วยส่งผล: ห้องเรียนที่สอน |
| teaching_group_id | FK → teaching_group | INTEGER | Y | หน่วยส่งผล: ชุมนุม |
| round_no |  | SMALLINT | N | รอบที่ 1, 2, 3 … ของหน่วยนั้น |
| submitted_by | **FK → registry.app_user** | INTEGER | N | ผู้ส่ง (ครูหลัก หรือครูที่ปรึกษาชุมนุม) |
| submitted_at |  | TIMESTAMPTZ | N | เวลาส่ง |
| reviewer_id | **FK → registry.app_user** | INTEGER | Y | ผู้ตรวจ |
| decision |  | VARCHAR(20) | Y | NULL รอตรวจ · `approved` · `returned` ตีกลับ · `unlocked` ปลดล็อกหลังอนุมัติ |
| decision_reason |  | TEXT | Y | **บังคับเมื่อ `returned`** |
| decided_at |  | TIMESTAMPTZ | Y | เวลาตัดสิน |
| is_self_review |  | BOOLEAN | N | ผู้ตรวจเป็นครูของหน่วยนั้นเอง ([ADR 0007](../../docs/adr/grading/0007-self-review-allowed-with-label.md)) ค่าเริ่มต้น `false` |
|  | CHECK (`num_nonnulls(class_subject_id, teaching_group_id) = 1`) |  |  |  |
|  | UK (class_subject_id, round_no) · UK (teaching_group_id, round_no) |  |  |  |
|  | UNIQUE INDEX (class_subject_id) WHERE decision IS NULL · เช่นเดียวกันกับ teaching_group_id |  |  | รอตรวจได้ทีละ 1 รอบ |
|  | CHECK (`decision IN ('approved', 'returned', 'unlocked')`) |  |  |  |
|  | CHECK (`decision IS DISTINCT FROM 'returned' OR decision_reason IS NOT NULL`) |  |  |  |
|  | CHECK (`(decision IS NULL) = (decided_at IS NULL)`) |  |  |  |

#### 28. review_note

หมุดข้อสังเกต

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| review_note_id | PK | INTEGER | N | รหัส |
| grade_submission_id | FK → grade_submission | INTEGER | N | รอบการตรวจ |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน |
| assessment_item_id | FK → assessment_item | INTEGER | Y | ปักที่ช่องคะแนน |
| trait_item_id | FK → trait_item | SMALLINT | Y | ปักที่ช่องประเมิน |
| note_text |  | TEXT | N | ข้อความ |
| is_resolved |  | BOOLEAN | N | ครูกด "แก้แล้ว" |
| resolved_at |  | TIMESTAMPTZ | Y | เวลาที่กดแก้แล้ว |
| created_by | **FK → registry.app_user** | INTEGER | N | ผู้ปักหมุด |
| created_at |  | TIMESTAMPTZ | N | เวลาปักหมุด |
|  | CHECK (`num_nonnulls(assessment_item_id, trait_item_id) <= 1`) |  |  | ว่างทั้งคู่ = ปักทั้งแถว (ชุมนุมใช้แบบนี้เท่านั้น) |
|  | CHECK (`is_resolved = (resolved_at IS NOT NULL)`) |  |  |  |

#### 29. unlock_request

คำขอปลดล็อก

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| unlock_request_id | PK | INTEGER | N | รหัส |
| grade_submission_id | FK → grade_submission | INTEGER | N | รอบที่ได้รับอนุมัติและขอปลดล็อก (หน่วยส่งผลหาได้จากรอบนี้) |
| requested_by | **FK → registry.app_user** | INTEGER | N | ผู้ขอ (ครูหลัก) |
| reason |  | TEXT | N | เหตุผล |
| requested_at |  | TIMESTAMPTZ | N | เวลายื่น |
| status |  | VARCHAR(20) | N | `pending` · `approved` · `rejected` |
| decided_by | **FK → registry.app_user** | INTEGER | Y | ผู้พิจารณา |
| decided_at |  | TIMESTAMPTZ | Y | เวลาพิจารณา |
| reject_reason |  | TEXT | Y | **บังคับเมื่อ `rejected`** |
|  | UNIQUE INDEX (grade_submission_id) WHERE status = 'pending' |  |  | ค้างได้ทีละ 1 คำขอ |
|  | CHECK (`status IN ('pending', 'approved', 'rejected')`) |  |  |  |
|  | CHECK (`status <> 'rejected' OR reject_reason IS NOT NULL`) |  |  |  |
|  | CHECK (`(status = 'pending') = (decided_at IS NULL)`) |  |  |  |

#### 30. grade_change_log

ประวัติการแก้ไข

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| change_log_id | PK | BIGINT | N | รหัส |
| class_subject_id | FK → class_subject | INTEGER | Y | หน่วยส่งผล |
| teaching_group_id | FK → teaching_group | INTEGER | Y | หน่วยส่งผล |
| student_id | **FK → registry.student** | INTEGER | Y | NULL ถ้าเป็นการแก้โครงสร้าง |
| change_type |  | VARCHAR(20) | N | `score` · `trait` · `structure` · `remedial` · `activity` · `attendance` (แก้การเช็คชื่อหลังบันทึก ขอบเขต 4) · `ms_waiver` (บันทึกหรือยกเลิกการปลด มส ขอบเขต 4) |
| field_label |  | VARCHAR(150) | N | สิ่งที่แก้ เช่น `ทดสอบย่อย 1` |
| old_value |  | TEXT | Y | ค่าเดิม |
| new_value |  | TEXT | Y | ค่าใหม่ |
| reason |  | TEXT | Y | เหตุผล · บังคับเมื่อแก้การเช็คชื่อจาก ขาด เป็น มา (อย่างน้อย 10 ตัวอักษร) และเมื่อบันทึกหรือยกเลิกการปลด มส ([grading ADR 0013](../../docs/adr/grading/0013-attendance-backfill-strict-edit-ms-waiver.md)) |
| changed_by | **FK → registry.app_user** | INTEGER | N | ผู้แก้ไข |
| changed_at |  | TIMESTAMPTZ | N | เวลา |
|  | CHECK (`num_nonnulls(class_subject_id, teaching_group_id) = 1`) |  |  |  |
|  | CHECK (`change_type IN ('score', 'trait', 'structure', 'remedial', 'activity', 'attendance', 'ms_waiver')`) |  |  |  |

### ตารางสอน

#### 31. teacher_subject

วิชาที่ครูสอนได้

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| employee_id | **PK, FK → registry.employee** | INTEGER | N | ครู |
| subject_id | PK, FK → subject | INTEGER | N | รายวิชาที่สอนได้ |

#### 32. timetable_version

ฉบับตารางสอน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| timetable_version_id | PK | INTEGER | N | รหัส |
| semester_id | **FK → registry.semester** | INTEGER | N | ภาคเรียน |
| version_name |  | VARCHAR(150) | N | เช่น `ตารางสอน 2/2569`, `ร่าง ปรับห้อง Lab` |
| status |  | VARCHAR(20) | N | `draft` ฉบับร่าง · `published` ฉบับเผยแพร่ · `old` ฉบับเก่า |
| based_on_id | FK → timetable_version | INTEGER | Y | คัดลอกมาจากฉบับใด (ข้ามภาคเรียนได้) |
| teacher_max_per_day |  | SMALLINT | N | เงื่อนไขมาตรฐาน: ครูสอนไม่เกินกี่คาบต่อวัน ค่าเริ่มต้น `5` |
| teacher_max_consecutive |  | SMALLINT | N | ครูสอนติดกันไม่เกินกี่คาบ ค่าเริ่มต้น `3` |
| teacher_max_per_week |  | SMALLINT | N | ครูสอนไม่เกินกี่คาบต่อสัปดาห์ ค่าเริ่มต้น `24` |
| created_by | **FK → registry.app_user** | INTEGER | N | ผู้สร้าง |
| published_at |  | TIMESTAMPTZ | Y | เวลาเผยแพร่ |
| published_by | **FK → registry.app_user** | INTEGER | Y | ผู้เผยแพร่ |
|  | UNIQUE INDEX (semester_id) WHERE status = 'published' |  |  | 1 ภาคเรียนมีฉบับเผยแพร่ได้ทีละฉบับ |
|  | CHECK (`status IN ('draft', 'published', 'old')`) |  |  |  |
|  | CHECK (`(status = 'draft') = (published_at IS NULL)`) |  |  | ฉบับเก่าเคยเผยแพร่มาก่อนเสมอ |

#### 33. time_structure

โครงสร้างเวลาของช่วงชั้น

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| time_structure_id | PK | INTEGER | N | รหัส |
| timetable_version_id | FK → timetable_version | INTEGER | N | ฉบับ |
| structure_name |  | VARCHAR(50) | N | ชื่อช่วงชั้น เช่น `ม.ต้น` |
| school_days |  | SMALLINT[] | N | วันที่มีเรียน เช่น `{1,2,3,4,5}` |
|  | UK (timetable_version_id, structure_name) |  |  |  |
|  | UK (time_structure_id, timetable_version_id) |  |  | ให้ `time_structure_grade_level` อ้างแบบ composite FK |
|  | CHECK (`school_days <@ '{1,2,3,4,5,6,7}'` AND `cardinality(school_days) > 0`) |  |  |  |

#### 34. time_structure_grade_level

ระดับชั้นในช่วงชั้น

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| time_structure_id | FK (time_structure_id, timetable_version_id) → time_structure | INTEGER | N | ช่วงชั้น |
| timetable_version_id | (ส่วนหนึ่งของ FK ข้างบน) | INTEGER | N | ซ้ำจาก `time_structure` เพื่อบังคับ UK ข้างล่าง |
| education_level_id | **FK → registry.education_level** | INTEGER | N | ระดับชั้น |
|  | PK (time_structure_id, education_level_id) |  |  |  |
|  | UK (timetable_version_id, education_level_id) |  |  | ระดับชั้นหนึ่งอยู่ได้ช่วงชั้นเดียวในฉบับ |

#### 35. period

คาบและช่วงพัก

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| period_id | PK | INTEGER | N | รหัส |
| time_structure_id | FK → time_structure | INTEGER | N | ช่วงชั้น |
| period_type |  | VARCHAR(20) | N | `class` คาบเรียน · `break` พัก · `homeroom` โฮมรูม |
| period_no |  | SMALLINT | Y | คาบที่ 1, 2, … · NULL สำหรับพักและโฮมรูม |
| period_name |  | VARCHAR(50) | Y | เช่น `พักกลางวัน` |
| start_time |  | TIME | N | เวลาเริ่ม |
| end_time |  | TIME | N | เวลาจบ |
|  | UK (time_structure_id, period_no) |  |  |  |
|  | EXCLUDE USING gist (time_structure_id WITH =, tsrange(...) WITH &&) |  |  | ช่วงเวลาในช่วงชั้นเดียวกันห้ามทับกัน (ดูหมายเหตุ) |
|  | CHECK (`start_time < end_time`) · CHECK (`(period_type = 'class') = (period_no IS NOT NULL)`) |  |  |  |

#### 36. locked_activity

กิจกรรมล็อกเวลา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| locked_activity_id | PK | INTEGER | N | รหัส |
| timetable_version_id | FK → timetable_version | INTEGER | N | ฉบับ |
| activity_name |  | VARCHAR(100) | N | เช่น `ชุมนุม`, `ประชุมระดับ` |
| scope |  | VARCHAR(10) | N | `school` ทั้งโรงเรียน · `stage` ช่วงชั้น · `level` ระดับชั้น |
| time_structure_id | FK → time_structure | INTEGER | Y | ช่วงชั้น เมื่อ `scope = 'stage'` |
| education_level_id | **FK → registry.education_level** | INTEGER | Y | ระดับชั้น เมื่อ `scope = 'level'` |
| day_of_week |  | SMALLINT | N | วัน |
| period_nos |  | SMALLINT[] | N | คาบที่ล็อก เช่น `{7}` |
| staff_mode |  | VARCHAR(10) | N | ครูที่ต้องเข้าร่วม: `advisor` ครูประจำชั้น · `all` ครูทุกคน · `teachers` ระบุรายคน · `none` ไม่มี |
| lock_classes |  | BOOLEAN | N | ห้องเรียนในขอบเขตห้ามมีคาบเรียนช่วงนี้ |
|  | CHECK (`scope IN ('school', 'stage', 'level')`) · CHECK (`staff_mode IN ('advisor', 'all', 'teachers', 'none')`) |  |  |  |
|  | CHECK (`(scope = 'stage') = (time_structure_id IS NOT NULL)`) · CHECK (`(scope = 'level') = (education_level_id IS NOT NULL)`) |  |  |  |

#### 37. locked_activity_teacher

ครูที่ต้องเข้าร่วมกิจกรรม

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| locked_activity_id | PK, FK → locked_activity | INTEGER | N | กิจกรรม |
| employee_id | **PK, FK → registry.employee** | INTEGER | N | ครู (ใช้เมื่อ `staff_mode = 'teachers'`) |

#### 38. teacher_condition

เงื่อนไขรายครู

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| timetable_version_id | PK, FK → timetable_version | INTEGER | N | ฉบับ |
| employee_id | **PK, FK → registry.employee** | INTEGER | N | ครู |
| max_per_day |  | SMALLINT | Y | NULL = ใช้ค่ามาตรฐานของฉบับ |
| max_consecutive |  | SMALLINT | Y |  |
| max_per_week |  | SMALLINT | Y |  |
|  | CHECK (`num_nonnulls(max_per_day, max_consecutive, max_per_week) > 0`) |  |  |  |

#### 39. subject_condition

เงื่อนไขรายวิชา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| subject_condition_id | PK | INTEGER | N | รหัส |
| timetable_version_id | FK → timetable_version | INTEGER | N | ฉบับ |
| subject_id | FK → subject | INTEGER | N | รายวิชา |
| room_type |  | VARCHAR(20) | Y | ประเภทห้องที่ต้องใช้ (ค่าชุดเดียวกับ `registry.school_room.room_type`) |
| max_per_day |  | SMALLINT | Y | คาบต่อวันสูงสุด |
| double_period |  | BOOLEAN | N | ต้องเรียนคาบคู่ |
| max_consecutive |  | SMALLINT | Y | คาบติดกันสูงสุด |
| preferred_time |  | VARCHAR(10) | Y | ข้อพึงประสงค์ `morning` · `afternoon` |
| priority |  | SMALLINT | Y | ระดับความสำคัญตอนจัดอัตโนมัติ (มากจัดก่อน) |
|  | UK (timetable_version_id, subject_id) |  |  |  |
|  | CHECK (`preferred_time IN ('morning', 'afternoon')`) |  |  |  |

#### 40. subject_forbidden_slot

เวลาที่ห้ามจัดวิชา

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| subject_condition_id | PK, FK → subject_condition | INTEGER | N | เงื่อนไขวิชา |
| day_of_week | PK | SMALLINT | N | วัน |
| period_no | PK | SMALLINT | N | คาบที่ (ตามโครงสร้างเวลาของห้องที่เรียน) |

#### 41. room_unavailability

ช่วงที่ห้องไม่พร้อมใช้

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| room_unavailability_id | PK | INTEGER | N | รหัส |
| timetable_version_id | FK → timetable_version | INTEGER | N | ฉบับ |
| school_room_id | **FK → registry.school_room** | INTEGER | N | ห้อง |
| day_of_week |  | SMALLINT | N | วัน |
| start_time |  | TIME | N | เวลาเริ่ม |
| end_time |  | TIME | N | เวลาจบ |
| note |  | TEXT | Y | เช่น `ปิดปรับปรุงระบบเครือข่าย` |
|  | CHECK (`start_time < end_time`) |  |  |  |

#### 42. timetable_entry

คาบในตารางสอน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| timetable_entry_id | PK | BIGINT | N | รหัส |
| timetable_version_id | FK → timetable_version | INTEGER | N | ฉบับ |
| class_subject_id | FK (class_subject_id, classroom_id) → class_subject | INTEGER | N | ห้องเรียนที่สอน |
| classroom_id | (ส่วนหนึ่งของ FK ข้างบน) | INTEGER | N | ซ้ำจาก `class_subject` เพื่อบังคับ UK ข้างล่าง |
| day_of_week |  | SMALLINT | N | วัน |
| period_id | FK → period | INTEGER | N | คาบ (`period_type = 'class'` ของโครงสร้างเวลาที่ห้องนี้ใช้) |
| school_room_id | **FK → registry.school_room** | INTEGER | Y | ห้องที่เรียน · NULL = ยังไม่กำหนด |
| is_locked |  | BOOLEAN | N | admin ล็อกไว้ การจัดอัตโนมัติจะไม่ย้าย |
| source |  | VARCHAR(10) | N | ที่มา `manual` จัดเอง · `auto` จัดอัตโนมัติ · `import` นำเข้า Excel · `copy` คัดลอกจากฉบับอื่น · `request` จากคำร้อง |
|  | UK (timetable_version_id, classroom_id, day_of_week, period_id) |  |  | ห้องเรียนมีวิชาเดียวต่อคาบ |
|  | UK (timetable_entry_id, class_subject_id) |  |  | ให้ `attendance_session` (ขอบเขต 4) อ้างแบบ composite FK |
|  | CHECK (`source IN ('manual', 'auto', 'import', 'copy', 'request')`) |  |  |  |

#### 43. timetable_entry_teacher

ครูของคาบ

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| timetable_entry_id | PK, FK → timetable_entry | BIGINT | N | คาบ |
| employee_id | **PK, FK → registry.employee** | INTEGER | N | ครู |

#### 44. teacher_unavailability

เวลาไม่ว่างของครู

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| teacher_unavailability_id | PK | INTEGER | N | รหัส |
| semester_id | **FK → registry.semester** | INTEGER | N | ภาคเรียน |
| employee_id | **FK → registry.employee** | INTEGER | N | ครู |
| day_of_week |  | SMALLINT | N | วัน |
| start_time |  | TIME | N | เวลาเริ่ม |
| end_time |  | TIME | N | เวลาจบ |
| reason |  | VARCHAR(30) | N | `meeting` ประชุม · `administration` งานบริหาร / งานฝ่าย · `supervision` คุมกิจกรรม / นักกีฬา · `other_school` อื่น ๆ ในโรงเรียน |
| note |  | TEXT | Y | รายละเอียด |
| status |  | VARCHAR(20) | N | `pending` · `approved` · `rejected` |
| entered_by | **FK → registry.app_user** | INTEGER | N | ผู้กรอก (ครูเอง หรือ admin กรอกแทน) |
| decided_by | **FK → registry.app_user** | INTEGER | Y | ผู้พิจารณา |
| decided_at |  | TIMESTAMPTZ | Y | เวลาพิจารณา |
| admin_note |  | TEXT | Y | หมายเหตุจาก admin |
|  | CHECK (`start_time < end_time`) · CHECK (`status IN ('pending', 'approved', 'rejected')`) |  |  |  |
|  | CHECK (`reason IN ('meeting', 'administration', 'supervision', 'other_school')`) |  |  |  |
|  | CHECK (`(status = 'pending') = (decided_at IS NULL)`) |  |  |  |

#### 45. schedule_change_request

คำร้องขอเปลี่ยนการจัด

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| request_id | PK | INTEGER | N | รหัส |
| timetable_entry_id | FK → timetable_entry | BIGINT | N | คาบที่ขอเปลี่ยน (อยู่ในฉบับเผยแพร่ตอนยื่น จึงได้ฉบับและภาคเรียนด้วย) |
| requested_by | **FK → registry.app_user** | INTEGER | N | ครูผู้ยื่น |
| request_type |  | VARCHAR(10) | N | `move` ย้ายคาบ · `swap` สลับคาบของตนเอง · `room` เปลี่ยนห้องเรียน |
| target_day |  | SMALLINT | Y | `move`: วันที่ขอย้ายไป |
| target_period_id | FK → period | INTEGER | Y | `move`: คาบที่ขอย้ายไป |
| target_room_id | **FK → registry.school_room** | INTEGER | Y | `room`: ห้องที่ขอใช้ |
| target_swap_entry_id | FK → timetable_entry | BIGINT | Y | `swap`: คาบที่ขอสลับด้วย |
| reason |  | VARCHAR(100) | N | เหตุผลที่เลือกจากรายการ เช่น `สอนติดกันเกินไป` |
| note |  | TEXT | N | หมายเหตุ (บังคับตาม GLOSSARY) |
| status |  | VARCHAR(20) | N | `pending` รออนุมัติ · `approved` อนุมัติ · `modified` อนุมัติพร้อมแก้ไข · `rejected` ไม่อนุมัติ · `cancelled` ครูยกเลิก |
| final_day |  | SMALLINT | Y | `modified`: วันที่ admin เลือกแทน |
| final_period_id | FK → period | INTEGER | Y | `modified`: คาบที่ admin เลือกแทน |
| final_room_id | **FK → registry.school_room** | INTEGER | Y | `modified`: ห้องที่ admin เลือกแทน |
| final_swap_entry_id | FK → timetable_entry | BIGINT | Y | `modified`: คาบที่ admin ให้สลับแทน |
| admin_note |  | TEXT | Y | หมายเหตุจาก admin (บังคับเมื่อ `rejected` หรือ `modified`) |
| decided_by | **FK → registry.app_user** | INTEGER | Y | ผู้พิจารณา |
| decided_at |  | TIMESTAMPTZ | Y | เวลาพิจารณา |
| result_version_id | FK → timetable_version | INTEGER | Y | ฉบับเผยแพร่ใหม่ที่สร้างจากการอนุมัติ (ADR 0001) |
|  | CHECK (`request_type IN ('move', 'swap', 'room')`) |  |  |  |
|  | CHECK (`status IN ('pending', 'approved', 'modified', 'rejected', 'cancelled')`) |  |  |  |
|  | CHECK เป้าหมายตรงกับประเภท: `move` มี target_day + target_period_id · `swap` มี target_swap_entry_id · `room` มี target_room_id |  |  |  |
|  | CHECK (`(status IN ('approved', 'modified')) = (result_version_id IS NOT NULL)`) |  |  |  |

#### 46. timetable_history

ประวัติการเปลี่ยนแปลง

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| timetable_history_id | PK | BIGINT | N | รหัส |
| semester_id | **FK → registry.semester** | INTEGER | N | ภาคเรียน |
| timetable_version_id | FK → timetable_version | INTEGER | Y | ฉบับที่เกี่ยวข้อง |
| action |  | VARCHAR(50) | N | เช่น `สร้างฉบับร่าง`, `เผยแพร่`, `ยื่นคำร้อง`, `อนุมัติคำร้อง` |
| detail |  | TEXT | Y | รายละเอียดที่แสดงในหน้าประวัติ |
| actor_id | **FK → registry.app_user** | INTEGER | Y | ผู้ทำ · NULL = ระบบ |
| occurred_at |  | TIMESTAMPTZ | N | เวลา |

#### 47. notification

การแจ้งเตือน

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| notification_id | PK | BIGINT | N | รหัส |
| recipient_user_id | **FK → registry.app_user** | INTEGER | Y | ผู้รับรายคน |
| recipient_role |  | VARCHAR(20) | Y | ผู้รับเป็นบทบาท `admin` (ทุกคนในงานวิชาการเห็น) |
| title |  | VARCHAR(150) | N | หัวข้อ |
| body |  | TEXT | Y | ข้อความ |
| link |  | VARCHAR(255) | Y | หน้าที่เปิดเมื่อกด เช่น `timetable-approvals.html` |
| read_at |  | TIMESTAMPTZ | Y | เวลาที่อ่าน · NULL = ยังไม่อ่าน |
|  | CHECK (`num_nonnulls(recipient_user_id, recipient_role) = 1`) · CHECK (`recipient_role IN ('admin')`) |  |  |  |

### เช็คชื่อ

#### 48. attendance_session

คาบที่เช็คชื่อแล้ว

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| attendance_session_id | PK | BIGINT | N | รหัส |
| timetable_entry_id | FK (timetable_entry_id, class_subject_id) → timetable_entry | BIGINT | N | คาบในตารางสอนฉบับเผยแพร่ ณ วันนั้น (บอกคาบ เวลา และครู) |
| class_subject_id | (ส่วนหนึ่งของ FK ข้างบน) | INTEGER | N | ห้องเรียนที่สอน ซ้ำจาก `timetable_entry` เพราะคำนวณเวลาเรียนรายห้องเรียนที่สอนบ่อยที่สุด และ `timetable_entry` ของแต่ละฉบับเป็นคนละแถว |
| class_date |  | DATE | N | วันที่สอน |
| session_status |  | VARCHAR(20) | N | `checked` เช็คชื่อแล้ว · `no_class` คาบนี้ไม่มีการเรียน (เช่น ไปทัศนศึกษา สอบกลางภาค) |
| note |  | TEXT | Y | เหตุผล บังคับเมื่อ `no_class` |
| fill_method |  | VARCHAR(20) | Y | วิธีเติมข้อมูลเมื่อเช็คชื่อย้อนหลัง: `previous` อิงคาบก่อนหน้า · `morning` อิงคาบเช้า · `all_present` ให้ทุกคนมา · NULL = เช็คตามปกติ |
| checked_by | **FK → registry.app_user** | INTEGER | N | ผู้เช็คชื่อ |
| checked_at |  | TIMESTAMPTZ | N | เวลาที่บันทึกล่าสุด |
|  | UK (timetable_entry_id, class_date) |  |  |  |
|  | CHECK (`session_status IN ('checked', 'no_class')`) |  |  |  |
|  | CHECK (`session_status <> 'no_class' OR note IS NOT NULL`) |  |  |  |
|  | CHECK (`fill_method IN ('previous', 'morning', 'all_present')`) |  |  |  |

#### 49. attendance_record

สถานะการเข้าเรียนของนักเรียนในคาบ

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| attendance_record_id | PK | BIGINT | N | รหัส |
| attendance_session_id | FK → attendance_session | BIGINT | N | คาบ |
| student_id | **FK → registry.student** | INTEGER | N | นักเรียน |
| status |  | VARCHAR(10) | N | `present` มา · `late` สาย · `leave` ลา · `absent` ขาด (มา และ สาย นับเป็นเวลาเรียน) |
|  | UK (attendance_session_id, student_id) |  |  |  |
|  | CHECK (`status IN ('present', 'late', 'leave', 'absent')`) |  |  |  |

#### 50. ms_waiver

การปลด มส

| Column | Key | Type | Null | Description |
| --- | --- | --- | --- | --- |
| ms_waiver_id | PK | INTEGER | N | รหัส |
| student_subject_result_id | FK → student_subject_result | INTEGER | N | ผลการเรียนของนักเรียนที่ได้รับการปลด มส ([ขอบเขต 2](../../db/design/02-grading.md)) |
| waiver_type |  | VARCHAR(20) | N | `force_majeure` มีเหตุสุดวิสัย ได้รับอนุมัติให้มีสิทธิ์สอบ (ตัดสินผลตามปกติ) · `makeup` เรียนหรือทำงานชดเชยจนครบเวลา (ระดับผลการเรียนไม่เกิน 1) |
| approval_ref |  | VARCHAR(50) | N | เลขที่บันทึกอนุมัติของผู้บริหาร |
| reason |  | TEXT | N | เหตุผล |
| recorded_by | **FK → registry.app_user** | INTEGER | N | ครูผู้สอนที่บันทึก |
| recorded_at |  | TIMESTAMPTZ | N | เวลาที่บันทึก |
|  | UK (student_subject_result_id) |  |  |  |
|  | CHECK (`waiver_type IN ('force_majeure', 'makeup')`) |  |  |  |
