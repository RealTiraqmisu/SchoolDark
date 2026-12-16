# Data Dictionary ทีม C · schema `care` (ระบบดูแลช่วยเหลือนักเรียน) — ฉบับเต็ม

**อัปเดตล่าสุด:** 2026-12-15 · ต้นทาง: `materials/wiki/books/team-c-final-proj1.md บท การออกแบบฐานข้อมูล` บันทึกล่าสุด 2026-11-14 18:40

> **ฉบับเต็ม** · ทุกตาราง ทุกคอลัมน์ของทีม C จัดรูปแบบเดียวกับไฟล์ทีม B · ดูไวแค่ส่วนที่อ้างเรา → `data-dict-team-c-short.md`
> สร้างด้วย `materials/tools/erd-overview/build_team_dicts.py` · **ห้ามแก้มือ** · ทีมนี้แก้ตาราง → ส่งไฟล์ใหม่มาที่ `materials/raw/erd/from-team-c/` แล้วรันสคริปต์ (ดู `README.md`)
> ช่องที่ชี้ตารางของเรา (registry) ทำตัวหนา

> ทีม C ยังไม่ได้ส่ง data dict แยก ไฟล์นี้อ่านจากเล่ม proj1 ของทีม C · ทีม C ใช้ชื่อตาราง PascalCase · PK เป็น UUID · เรียกภาคเรียนว่า `term_id` (ต่างจากข้อตกลงของเรา ยังไม่ได้คุย)

ทีม C มี 41 ตาราง · 390 คอลัมน์ · ⚠️ = ตารางที่ยังชนกับตารางของเรา

## 1. รายชื่อตาราง

| # | ตาราง | ส่วน | ชนกับตารางเรา |
|---|---|---|---|
| 1 | `TeacherResponsibility` ⚠️ | ข้อมูลร่วมของระบบ | `classroom_homeroom_teacher` |
| 2 | `ParentStudentLink` ⚠️ | ข้อมูลร่วมของระบบ | `student_guardian` |
| 3 | `Notification` ⚠️ | ข้อมูลร่วมของระบบ | `email_template` |
| 4 | `FileObject` ⚠️ | ข้อมูลร่วมของระบบ | `student_document` |
| 5 | `GenerationJob` | ข้อมูลร่วมของระบบ |  |
| 6 | `GenerationJobItem` | ข้อมูลร่วมของระบบ |  |
| 7 | `ChangeLog` ⚠️ | ข้อมูลร่วมของระบบ | `activity_log` |
| 8 | `HomeVisitPeriod` | การเยี่ยมบ้าน |  |
| 9 | `HomeVisit` | การเยี่ยมบ้าน |  |
| 10 | `HomeVisitAppointment` | การเยี่ยมบ้าน |  |
| 11 | `VisitTopic` | การเยี่ยมบ้าน |  |
| 12 | `VisitResultItem` | การเยี่ยมบ้าน |  |
| 13 | `RegistryCorrectionRequest` | การเยี่ยมบ้าน |  |
| 14 | `ScreeningDimension` | การคัดกรองนักเรียน |  |
| 15 | `ScreeningItem` | การคัดกรองนักเรียน |  |
| 16 | `Screening` | การคัดกรองนักเรียน |  |
| 17 | `ScreeningItemAnswer` | การคัดกรองนักเรียน |  |
| 18 | `RuleSetVersion` | พฤติกรรมและคะแนนความประพฤติ |  |
| 19 | `BehaviorRule` | พฤติกรรมและคะแนนความประพฤติ |  |
| 20 | `WatchThreshold` | พฤติกรรมและคะแนนความประพฤติ |  |
| 21 | `StudentWatch` | พฤติกรรมและคะแนนความประพฤติ |  |
| 22 | `BehaviorEntry` | พฤติกรรมและคะแนนความประพฤติ |  |
| 23 | `AssessmentForm` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 24 | `AssessmentQuestion` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 25 | `AssessmentRound` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 26 | `RoundCriterion` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 27 | `AssessmentAssignment` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 28 | `AssessmentAnswer` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 29 | `AssessmentResult` | แบบประเมิน SDQ / EQ / 9S Plus |  |
| 30 | `SupportCase` | การติดตามและช่วยเหลือนักเรียน |  |
| 31 | `CaseSource` | การติดตามและช่วยเหลือนักเรียน |  |
| 32 | `CaseActivity` | การติดตามและช่วยเหลือนักเรียน |  |
| 33 | `DesirableCharacteristic` | คุณลักษณะอันพึงประสงค์ |  |
| 34 | `CharacteristicRound` | คุณลักษณะอันพึงประสงค์ |  |
| 35 | `CharacteristicEvaluation` | คุณลักษณะอันพึงประสงค์ |  |
| 36 | `CharacteristicEvalItem` | คุณลักษณะอันพึงประสงค์ |  |
| 37 | `StudentCard` | บัตรนักเรียนและเอกสาร ปพ.3–7 |  |
| 38 | `DocumentType` | บัตรนักเรียนและเอกสาร ปพ.3–7 |  |
| 39 | `DocumentLayoutVersion` | บัตรนักเรียนและเอกสาร ปพ.3–7 |  |
| 40 | `DocumentRequest` | บัตรนักเรียนและเอกสาร ปพ.3–7 |  |
| 41 | `EducationDocument` | บัตรนักเรียนและเอกสาร ปพ.3–7 |  |

## 2. พจนานุกรมข้อมูล

### ข้อมูลร่วมของระบบ

#### 1. TeacherResponsibility

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `classroom_homeroom_teacher` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| responsibility_id | UUID | PK | รหัสการมอบหมาย |
| teacher_id | INTEGER | **FK → app_user, UNIQUE (teacher_id, student_id, term_id), NOT NULL** | ครูที่ปรึกษา |
| student_id | INTEGER | **FK → student, UNIQUE (teacher_id, student_id, term_id), NOT NULL** | นักเรียนที่รับผิดชอบ |
| term_id | INTEGER | **FK → semester, UNIQUE (teacher_id, student_id, term_id), NOT NULL** | ภาคเรียน |

#### 2. ParentStudentLink

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `student_guardian` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| link_id | UUID | PK | รหัสการเชื่อมบัญชี |
| parent_id | INTEGER | **FK → app_user, UNIQUE (parent_id, student_id), NOT NULL** | บัญชีผู้ปกครอง |
| student_id | INTEGER | **FK → student, UNIQUE (parent_id, student_id), UNIQUE (student_id) เฉพาะผู้ปกครองหลัก, NOT NULL** | นักเรียนที่ดูแล |
| is_primary | BOOLEAN | NOT NULL | ผู้ปกครองหลัก (ตอบแบบประเมินฝั่งผู้ปกครอง) |
| linked_at | TIMESTAMPTZ | NOT NULL | วันที่เชื่อมบัญชี |

#### 3. Notification

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `email_template` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| notification_id | UUID | PK | รหัสการแจ้งเตือน |
| recipient_id | INTEGER | **FK → app_user, NOT NULL** | ผู้รับ |
| event_type | VARCHAR(50) | NOT NULL | เรื่องที่แจ้ง เช่น เลยกำหนดติดตาม |
| entity_id | UUID | NOT NULL | รหัสข้อมูลที่แจ้ง ใช้ทำลิงก์ |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาแจ้ง |
| read_at | TIMESTAMPTZ |  | เวลาที่เปิดอ่าน (ว่าง = ยังไม่อ่าน) |
| email_status | ENUM email_status |  | queued รอส่ง, sent ส่งแล้ว, failed ส่งไม่สำเร็จ (ว่าง = ไม่ส่งอีเมล) |
| email_sent_at | TIMESTAMPTZ | มีค่าเมื่อ email_status = “sent” เท่านั้น | เวลาที่ส่งอีเมลสำเร็จ |

#### 4. FileObject

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `student_document` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| file_id | UUID | PK | รหัสไฟล์ |
| bucket | VARCHAR(63) | UNIQUE (bucket, object_key), NOT NULL | ที่เก็บไฟล์ใน MinIO |
| object_key | VARCHAR(500) | UNIQUE (bucket, object_key), NOT NULL | ที่อยู่ไฟล์ |
| file_name | VARCHAR(255) | NOT NULL | ชื่อไฟล์เดิม |
| content_type | VARCHAR(100) | NOT NULL | ชนิดไฟล์ เช่น image/jpeg |
| size_bytes | BIGINT | NOT NULL | ขนาดไฟล์ |
| uploaded_by | INTEGER | **FK → app_user** | ผู้อัปโหลด (ระบบสร้าง = ว่าง) |
| uploaded_at | TIMESTAMPTZ | NOT NULL | เวลาอัปโหลด |
| result_item_id | UUID | FK → VisitResultItem | หลักฐานของหัวข้อเยี่ยมบ้าน |
| behavior_entry_id | UUID | FK → BehaviorEntry | หลักฐานของบันทึกพฤติกรรม |

#### 5. GenerationJob

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| job_id | UUID | PK | รหัสงาน |
| job_type | ENUM generation_job_type | NOT NULL | report รายงาน, student_summary สรุปรายคน, card บัตร, document ปพ. |
| doc_type_code | VARCHAR(5) | FK → DocumentType | ประเภทเอกสาร (เฉพาะ ปพ.) |
| academic_year | SMALLINT | **FK → academic_year** | ปีการศึกษา (เฉพาะ ปพ.) |
| term_id | INTEGER | **FK → semester** | ภาคเรียน (เฉพาะรายงาน) |
| classroom_id | INTEGER | **FK → classroom** | ห้อง |
| student_id | INTEGER | **FK → student** | นักเรียน (เฉพาะสรุปรายคน) |
| request_id | UUID | FK → DocumentRequest, UNIQUE | คำขอ ปพ.7 ที่ทำให้ |
| output_file_id | UUID | FK → FileObject, UNIQUE | ไฟล์ที่สร้างได้ |
| filter_criteria | JSONB |  | เงื่อนไขของรายงาน |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ผู้สร้างหรือผู้ส่งออก |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาที่สร้างหรือส่งออก |
| source_fetched_at | TIMESTAMPTZ | NOT NULL | เวลาดึงข้อมูลจากทีม A/B |
| confirmed_at | TIMESTAMPTZ |  | เวลาที่ผู้ใช้ยืนยัน |

#### 6. GenerationJobItem

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| job_item_id | UUID | PK | รหัสรายการ |
| job_id | UUID | FK → GenerationJob, UNIQUE (job_id, student_id), NOT NULL | งานที่สร้าง |
| student_id | INTEGER | **FK → student, UNIQUE (job_id, student_id), NOT NULL** | นักเรียนที่เลือก |
| missing_fields | TEXT\[\] |  | ข้อมูลที่ขาด (ว่าง = ทำสำเร็จ) |

#### 7. ChangeLog

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `activity_log` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| change_id | UUID | PK | รหัสประวัติ |
| entity_type | ENUM change_entity_type | NOT NULL | ชนิดข้อมูลที่แก้ เช่น เยี่ยมบ้าน คัดกรอง พฤติกรรม |
| entity_id | UUID | NOT NULL | รหัสแถวที่ถูกแก้ |
| field | VARCHAR(60) | NOT NULL | สิ่งที่แก้ เช่น topic:3 |
| action | ENUM change_action | NOT NULL | edit แก้ไข, cancel ยกเลิก |
| old_value | TEXT |  | ค่าเดิม |
| new_value | TEXT |  | ค่าใหม่ |
| changed_by | INTEGER | **FK → app_user, NOT NULL** | ผู้แก้ |
| changed_at | TIMESTAMPTZ | NOT NULL | เวลาแก้ |

### การเยี่ยมบ้าน

#### 8. HomeVisitPeriod

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| period_id | UUID | PK | รหัส |
| term_id | INTEGER | **FK → semester, UNIQUE, NOT NULL** | ภาคเรียน |
| start_date | DATE | NOT NULL | วันเปิด |
| end_date | DATE | NOT NULL | วันปิด |
| result_edit_deadline | DATE | NOT NULL | วันปิดแก้ไขผล |
| verify_wait_days | SMALLINT | NOT NULL | จำนวนวันที่รอผู้ปกครองยืนยัน (ค่าเริ่ม 3) |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ผู้ตั้งค่า |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาตั้งค่า |

#### 9. HomeVisit

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| home_visit_id | UUID | PK | รหัส |
| student_id | INTEGER | **FK → student, UNIQUE (student_id, term_id), NOT NULL** | นักเรียน |
| term_id | INTEGER | **FK → semester, UNIQUE (student_id, term_id), NOT NULL** | ภาคเรียน |
| teacher_id | INTEGER | **FK → app_user, NOT NULL** | ครูผู้เยี่ยม |
| status | ENUM home_visit_status | NOT NULL | สถานะการเยี่ยมบ้าน (ค่าดูตารางท้ายส่วน) |
| contact_prefix | VARCHAR(20) |  | คำนำหน้าผู้ติดต่อ |
| contact_first_name | VARCHAR(100) |  | ชื่อผู้ติดต่อ |
| contact_last_name | VARCHAR(100) |  | นามสกุลผู้ติดต่อ |
| contact_phone | VARCHAR(20) |  | เบอร์ติดต่อ |
| address_note | TEXT |  | หมายเหตุที่อยู่ |
| available_slots | JSONB |  | วันเวลาที่ผู้ปกครองสะดวก |
| contact_updated_by | INTEGER | **FK → app_user** | ผู้แก้ข้อมูลติดต่อหรือวันที่สะดวก |
| contact_updated_at | TIMESTAMPTZ |  | เวลาแก้ |
| result_recorded_by | INTEGER | **FK → app_user** | ผู้บันทึกผลเยี่ยมบ้าน |
| result_submitted_at | TIMESTAMPTZ |  | เวลาส่งผล (ว่าง = ยังเป็นร่าง) |
| result_updated_at | TIMESTAMPTZ |  | แก้ผลล่าสุด (ว่าง = ยังไม่เริ่มบันทึกผล) |
| verify_requested_at | TIMESTAMPTZ |  | เวลาขอให้ผู้ปกครองยืนยันการเยี่ยม |
| verify_due_at | TIMESTAMPTZ |  | วันครบกำหนดยืนยัน |
| verify_response | ENUM visit_verify_response |  | confirmed ยืนยัน, disputed แย้ง, auto_confirmed ระบบยืนยันให้ (ว่าง = รอคำตอบ) |
| verify_responded_by | INTEGER | **FK → app_user** | ผู้ตอบ |
| verify_responded_at | TIMESTAMPTZ |  | เวลาตอบ |
| verify_note | TEXT |  | เหตุผลกรณีแย้ง |
| closed_at | TIMESTAMPTZ |  | เวลาปิด |

#### 10. HomeVisitAppointment

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| appointment_id | UUID | PK | รหัส |
| home_visit_id | UUID | FK → HomeVisit, UNIQUE (home_visit_id) เฉพาะนัดที่ใช้อยู่, UNIQUE (home_visit_id) เฉพาะคำขอที่รอพิจารณา, NOT NULL | การเยี่ยมบ้าน |
| kind | ENUM appointment_kind | NOT NULL | teacher ครูนัด, request ขอเลื่อน |
| appointment_at | TIMESTAMPTZ | NOT NULL | วันเวลานัด (คำขอ = วันที่เสนอใหม่) |
| status | ENUM appointment_status | NOT NULL | pending รอครูพิจารณา, active ใช้อยู่, rejected ไม่อนุมัติ, replaced ถูกแทนที่ |
| reason | TEXT |  | เหตุผลที่ขอเลื่อน (เฉพาะคำขอ) |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ครูผู้นัด หรือผู้ขอเลื่อน |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาสร้าง |
| decided_by | INTEGER | **FK → app_user** | ครูที่อนุมัติหรือปฏิเสธคำขอ |
| decided_at | TIMESTAMPTZ |  | เวลาพิจารณา |
| confirmed_at | TIMESTAMPTZ |  | เวลายืนยันนัด (ว่าง = รอยืนยัน) |
| confirmed_by | INTEGER | **FK → app_user** | ผู้ยืนยันนัด (ว่าง = ระบบยืนยันให้) |
| confirm_method | ENUM confirm_method |  | manual ผู้ใช้กดยืนยัน, auto ระบบยืนยัน (ว่าง = ยังไม่ยืนยัน) |

#### 11. VisitTopic

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| topic_id | SMALLINT | PK | รหัสหัวข้อ |
| section_no | SMALLINT | NOT NULL | หมวดของฟอร์ม 1–6 |
| topic_key | VARCHAR(40) | UNIQUE, NOT NULL | รหัสหัวข้อ เช่น drug_risk |
| topic_name | VARCHAR(200) | NOT NULL | ชื่อหัวข้อ |
| input_type | ENUM visit_input_type | NOT NULL | รูปแบบคำตอบของหัวข้อเยี่ยมบ้าน |
| options | JSONB |  | ตัวเลือกหรือช่องกรอกของหัวข้อ |
| prefill_from | ENUM visit_prefill_source |  | ดึงจากทีม B, previous_visit คัดลอกจากการเยี่ยมครั้งก่อน (ว่าง = กรอกใหม่ทุกครั้ง) |
| source_field | VARCHAR(50) |  | ฟิลด์ของทีม B ที่ใช้ดึงค่า |
| is_required | BOOLEAN | NOT NULL | บังคับกรอก หรือระบุ “ไม่มี” |
| accepts_files | BOOLEAN | NOT NULL | แนบไฟล์ได้ |
| is_risk_topic | BOOLEAN | NOT NULL | เป็นหัวข้อความเสี่ยง |
| sort_order | SMALLINT | NOT NULL | ลำดับ |

#### 12. VisitResultItem

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| result_item_id | UUID | PK | รหัสผลรายหัวข้อ |
| home_visit_id | UUID | FK → HomeVisit, UNIQUE (home_visit_id, topic_id), NOT NULL | การเยี่ยมบ้าน |
| topic_id | SMALLINT | FK → VisitTopic, UNIQUE (home_visit_id, topic_id), NOT NULL | หัวข้อ |
| prefill_value | JSONB |  | ค่าที่ระบบเติมให้ก่อนครูกรอก |
| answer | JSONB |  | คำตอบที่ครูบันทึก |
| is_none | BOOLEAN | NOT NULL | ระบุว่า “ไม่มี” |

#### 13. RegistryCorrectionRequest

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| request_id | UUID | PK | รหัสคำขอ |
| result_item_id | UUID | FK → VisitResultItem, NOT NULL | หัวข้อที่พบว่าข้อมูลทะเบียนผิด |
| field_key | VARCHAR(50) | NOT NULL | ช่องที่ขอแก้ เช่น first_name |
| old_value | TEXT |  | ค่าเดิมในระบบทะเบียน |
| new_value | TEXT | NOT NULL | ค่าที่ขอให้แก้ |
| status | ENUM registry_correction_status | NOT NULL | pending รอส่ง, sent ส่งให้ทีม B แล้ว, exported ส่งออกเป็นไฟล์แล้ว |
| requested_by | INTEGER | **FK → app_user, NOT NULL** | ครูผู้ขอ |
| requested_at | TIMESTAMPTZ | NOT NULL | เวลาขอ |
| sent_at | TIMESTAMPTZ |  | เวลาที่ส่งให้ทีม B หรือส่งออกเป็นไฟล์ |

### การคัดกรองนักเรียน

#### 14. ScreeningDimension

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| dimension_id | SMALLINT | PK | รหัสมิติ |
| name | VARCHAR(100) | NOT NULL | ชื่อมิติ |
| used_in_screening | BOOLEAN | NOT NULL | ใช้คัดกรองหรือไม่ (false = เป็นแค่ประเภทปัญหา) |
| sort_order | SMALLINT | NOT NULL | ลำดับ |

#### 15. ScreeningItem

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| item_id | UUID | PK | รหัส |
| dimension_id | SMALLINT | FK → ScreeningDimension, NOT NULL | มิติ |
| sub_dimension | VARCHAR(60) | NOT NULL | มิติย่อย เช่น ผลการเรียน |
| risk_level | ENUM screening_risk_level | NOT NULL | กลุ่มของข้อ: risk กลุ่มเสี่ยง, problem กลุ่มมีปัญหา |
| item_text | TEXT | NOT NULL | ข้อความ |
| value_type | ENUM screening_value_type | NOT NULL | ชนิดคำตอบ: boolean ใช่/ไม่ใช่, choice เลือกตัวเลือก, number ตัวเลข, text ข้อความ |
| source_field | VARCHAR(50) |  | แหล่งค่าตั้งต้น เช่น ผลการเรียนจากทีม A |
| is_required | BOOLEAN | NOT NULL | บังคับตอบ |
| sort_order | SMALLINT | NOT NULL | ลำดับ |

#### 16. Screening

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| screening_id | UUID | PK | รหัส |
| student_id | INTEGER | **FK → student, UNIQUE (student_id, term_id), NOT NULL** | นักเรียน |
| term_id | INTEGER | **FK → semester, UNIQUE (student_id, term_id), NOT NULL** | ภาคเรียน |
| teacher_id | INTEGER | **FK → app_user, NOT NULL** | ครูผู้คัดกรอง |
| processed_at | TIMESTAMPTZ |  | เวลาประมวลผล |
| completed_at | TIMESTAMPTZ |  | เวลาเสร็จ (ว่าง = กำลังดำเนินการ) |
| watch_reason | TEXT |  | เหตุผลที่ไม่เปิดกรณี (มีค่า = เฝ้าดูผลคัดกรอง) |

#### 17. ScreeningItemAnswer

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| answer_id | UUID | PK | รหัสคำตอบ |
| screening_id | UUID | FK → Screening, UNIQUE (screening_id, item_id), NOT NULL | การคัดกรอง |
| item_id | UUID | FK → ScreeningItem, UNIQUE (screening_id, item_id), NOT NULL | รายการ |
| prefilled_value | TEXT |  | ค่าตั้งต้นจากระบบ |
| value | TEXT |  | คำตอบ |
| answered_by | INTEGER | **FK → app_user** | ผู้ตอบ |
| answered_at | TIMESTAMPTZ |  | เวลาตอบ |

### พฤติกรรมและคะแนนความประพฤติ

#### 18. RuleSetVersion

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| version_id | UUID | PK | รหัส |
| academic_year | SMALLINT | **FK → academic_year, UNIQUE (academic_year, version_no), UNIQUE (academic_year) เฉพาะฉบับร่าง, NOT NULL** | ปีการศึกษา |
| version_no | SMALLINT | UNIQUE (academic_year, version_no), NOT NULL | เวอร์ชันที่ |
| status | ENUM rule_set_status | NOT NULL | draft ฉบับร่าง, published เผยแพร่แล้ว, superseded ถูกแทนที่ |
| starting_score | SMALLINT | NOT NULL | คะแนนตั้งต้น (ค่าเริ่ม 100) |
| max_score | SMALLINT |  | เพดานคะแนน (ว่าง = ไม่จำกัด) |
| min_score | SMALLINT | NOT NULL | คะแนนต่ำสุด (ค่าเริ่ม 0) |
| backdate_limit_days | SMALLINT | NOT NULL | บันทึกย้อนหลังได้กี่วัน |
| edit_window_days | SMALLINT | NOT NULL | แก้บันทึกได้ภายในกี่วัน |
| release_confirm_days | SMALLINT | NOT NULL | จำนวนวันที่รอครูที่ปรึกษายืนยันถอนเฝ้าระวัง |
| rule_edit_opens_on | DATE |  | วันเปิดแก้เกณฑ์ |
| rule_edit_closes_on | DATE |  | วันปิดแก้เกณฑ์ |
| effective_from | DATE |  | มีผลตั้งแต่ |
| effective_to | DATE |  | มีผลถึง |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ผู้สร้าง |
| published_by | INTEGER | **FK → app_user** | ผู้เผยแพร่ |
| published_at | TIMESTAMPTZ |  | เวลาเผยแพร่ |

#### 19. BehaviorRule

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| rule_id | UUID | PK | รหัส |
| version_id | UUID | FK → RuleSetVersion, UNIQUE (version_id, rule_key), NOT NULL | เวอร์ชัน |
| rule_key | VARCHAR(30) | UNIQUE (version_id, rule_key), NOT NULL | รหัสพฤติกรรมที่คงที่ข้ามเวอร์ชัน |
| behavior_name | VARCHAR(200) | NOT NULL | ชื่อพฤติกรรม |
| rule_type | ENUM behavior_rule_type | NOT NULL | ชนิดกฎมี deduct ตัดคะแนน, add เพิ่มคะแนน, refer ส่งต่อ |
| points | SMALLINT |  | คะแนน (ตัดเป็นลบ เพิ่มเป็นบวก ส่งต่อ = ว่าง) |
| action_level | VARCHAR(100) |  | ระดับการดำเนินการ เช่น ว่ากล่าวตักเตือน |
| recorder_role_ids | SMALLINT\[\] | NOT NULL | บทบาทที่บันทึกกฎนี้ได้ |
| change_type | ENUM rule_change_type | NOT NULL | unchanged ไม่เปลี่ยน, added เพิ่มใหม่, edited แก้ไข, cancelled ยกเลิก |
| change_reason | TEXT |  | เหตุผลที่แก้หรือยกเลิกกฎ |

#### 20. WatchThreshold

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| threshold_id | UUID | PK | รหัส |
| version_id | UUID | FK → RuleSetVersion, UNIQUE (version_id, level_name), UNIQUE (version_id, score_below), NOT NULL | เวอร์ชัน |
| level_name | VARCHAR(50) | UNIQUE (version_id, level_name), NOT NULL | ชื่อระดับ |
| score_below | SMALLINT | UNIQUE (version_id, score_below), NOT NULL | คะแนนต่ำกว่าค่านี้ |
| notify_roles | ENUM\[\] watch_notify_role | NOT NULL | แจ้งเพิ่ม: grade_head หัวหน้าระดับ, guidance ครูแนะแนว |
| change_reason | TEXT |  | เหตุผลที่เปลี่ยน |

#### 21. StudentWatch

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| watch_id | UUID | PK | รหัส |
| student_id | INTEGER | **FK → student, UNIQUE (student_id, academic_year) เฉพาะที่ยังไม่พ้นเฝ้าระวัง, NOT NULL** | นักเรียน |
| academic_year | SMALLINT | **FK → academic_year, UNIQUE (student_id, academic_year) เฉพาะที่ยังไม่พ้นเฝ้าระวัง, NOT NULL** | ปีการศึกษา |
| threshold_id | UUID | FK → WatchThreshold, NOT NULL | ระดับ |
| status | ENUM watch_status | NOT NULL | active เฝ้าระวังอยู่, pending_release รอครูที่ปรึกษายืนยันพ้น, released พ้นแล้ว |
| started_at | TIMESTAMPTZ | NOT NULL | เวลาเริ่ม |
| release_flagged_at | TIMESTAMPTZ |  | เวลาที่เข้าเงื่อนไขพ้น |
| kept_by | INTEGER | **FK → app_user** | ครูที่ปรึกษาที่เลือกคงสถานะล่าสุด |
| kept_at | TIMESTAMPTZ |  | เวลาที่เลือกคงสถานะ |
| keep_reason | TEXT |  | เหตุผลที่คงสถานะ |
| released_by | INTEGER | **FK → app_user** | ผู้ยืนยันพ้น |
| released_at | TIMESTAMPTZ |  | เวลาพ้น |

#### 22. BehaviorEntry

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| entry_id | UUID | PK | รหัส |
| student_id | INTEGER | **FK → student, NOT NULL** | นักเรียน |
| rule_id | UUID | FK → BehaviorRule, NOT NULL | กฎพฤติกรรมที่ใช้ |
| occurred_on | DATE | NOT NULL | วันที่เกิด |
| points | SMALLINT |  | คะแนน ณ วันบันทึก (ส่งต่อ = ว่าง) |
| detail | TEXT |  | รายละเอียด |
| backdate_reason | TEXT |  | เหตุผลบันทึกย้อนหลัง |
| status | ENUM behavior_entry_status | NOT NULL | active นับคะแนน, cancelled ครูยกเลิก, rule_cancelled กฎถูกยกเลิก |
| recorded_by | INTEGER | **FK → app_user, NOT NULL** | ผู้บันทึก |
| recorded_at | TIMESTAMPTZ | NOT NULL | เวลาบันทึก |
| cancelled_by | INTEGER | **FK → app_user** | ผู้ยกเลิก |
| cancelled_at | TIMESTAMPTZ |  | เวลายกเลิก |

### แบบประเมิน SDQ / EQ / 9S Plus

#### 23. AssessmentForm

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| form_id | SMALLINT | PK | รหัส |
| form_code | VARCHAR(15) | UNIQUE, NOT NULL | รหัสแบบ: SDQ, EQ_PRIMARY, EQ_SECONDARY, NINE_S_PLUS |
| form_name | VARCHAR(100) | NOT NULL | ชื่อแบบประเมิน |
| uses_response_days | BOOLEAN | NOT NULL | กำหนดจำนวนวันตอบแทนวันปิด |
| is_screening | BOOLEAN | NOT NULL | ใช้ต่อจากการคัดกรอง (9S Plus) |
| respondent_roles | ENUM\[\] respondent_role | NOT NULL | ผู้ตอบได้: student นักเรียน, teacher ครู, parent ผู้ปกครอง |
| student_min_age | SMALLINT |  | อายุต่ำสุดของฉบับนักเรียน (ว่าง = ไม่จำกัด) |
| student_max_age | SMALLINT |  | อายุสูงสุดของฉบับนักเรียน |

#### 24. AssessmentQuestion

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| question_id | UUID | PK | รหัส |
| form_id | SMALLINT | FK → AssessmentForm, NOT NULL | แบบประเมิน |
| respondent_role | ENUM respondent_role |  | ฉบับของ: student นักเรียน, teacher ครู, parent ผู้ปกครอง (ว่าง = ทุกฉบับ) |
| part | VARCHAR(30) |  | ส่วนหรือด้านของแบบ |
| item_no | SMALLINT | NOT NULL | ข้อที่ |
| question_text | TEXT | NOT NULL | ข้อความ |
| answer_type | VARCHAR(10) | NOT NULL | ชนิดคำตอบ |
| is_reverse_scored | BOOLEAN | NOT NULL | กลับคะแนน |

#### 25. AssessmentRound

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| round_id | UUID | PK | รหัส |
| form_id | SMALLINT | FK → AssessmentForm, NOT NULL | แบบประเมิน |
| term_id | INTEGER | **FK → semester, NOT NULL** | ภาคเรียน |
| opens_on | DATE | NOT NULL | วันเปิด |
| closes_on | DATE |  | วันปิด |
| response_days | SMALLINT |  | จำนวนวันตอบ |
| reminder_days_before | SMALLINT | NOT NULL | เตือนก่อนครบกี่วัน |
| target_grade_levels | SMALLINT\[\] |  | กลุ่มเป้าหมาย: ระดับชั้น |
| target_classroom_ids | INTEGER\[\] |  | กลุ่มเป้าหมาย: ห้อง |
| target_student_ids | INTEGER\[\] |  | กลุ่มเป้าหมาย: นักเรียนรายคน |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ผู้สร้าง |
| confirmed_at | TIMESTAMPTZ |  | เวลายืนยัน (ว่าง = ร่าง) |

#### 26. RoundCriterion

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| criterion_id | UUID | PK | รหัส |
| round_id | UUID | FK → AssessmentRound, NOT NULL | รอบ |
| scale_key | VARCHAR(30) | NOT NULL | ด้านที่แปลผล (scale) |
| result_level | VARCHAR(20) | NOT NULL | ผลแปล เช่น ปกติ / เสี่ยง / มีปัญหา |
| min_score | NUMERIC(6,2) | NOT NULL | คะแนนต่ำสุด |
| max_score | NUMERIC(6,2) | NOT NULL | คะแนนสูงสุด |

#### 27. AssessmentAssignment

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| assignment_id | UUID | PK | รหัส |
| round_id | UUID | FK → AssessmentRound, UNIQUE (round_id, student_id, respondent_role), NOT NULL | รอบ |
| student_id | INTEGER | **FK → student, UNIQUE (round_id, student_id, respondent_role), NOT NULL** | นักเรียนที่ถูกประเมิน |
| respondent_role | ENUM respondent_role | UNIQUE (round_id, student_id, respondent_role), NOT NULL | ผู้ตอบ: student นักเรียน, teacher ครู, parent ผู้ปกครอง |
| respondent_id | INTEGER | **FK → app_user, NOT NULL** | ผู้ตอบ |
| due_at | TIMESTAMPTZ | NOT NULL | ครบกำหนด |
| status | ENUM assignment_status | NOT NULL | สถานะการตอบแบบประเมิน (ค่าดูตารางท้ายส่วน) |
| source_screening_id | UUID | FK → Screening, UNIQUE | การคัดกรองที่ส่งต่อมา (ถ้ามี) |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาสร้าง |
| first_submitted_at | TIMESTAMPTZ |  | ส่งครั้งแรก |
| declined_at | TIMESTAMPTZ |  | ปฏิเสธการตอบ |

#### 28. AssessmentAnswer

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| answer_id | UUID | PK | รหัสคำตอบ |
| assignment_id | UUID | FK → AssessmentAssignment, UNIQUE (assignment_id, question_id), NOT NULL | การมอบหมาย |
| question_id | UUID | FK → AssessmentQuestion, UNIQUE (assignment_id, question_id), NOT NULL | คำถาม |
| answer_value | VARCHAR(50) |  | คำตอบ |
| answered_at | TIMESTAMPTZ | NOT NULL | เวลาตอบ |

#### 29. AssessmentResult

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| result_id | UUID | PK | รหัส |
| assignment_id | UUID | FK → AssessmentAssignment, UNIQUE (assignment_id, version_no, scale_key), NOT NULL | การมอบหมาย |
| version_no | SMALLINT | UNIQUE (assignment_id, version_no, scale_key), NOT NULL | เวอร์ชันของการคำนวณ |
| scale_key | VARCHAR(30) | UNIQUE (assignment_id, version_no, scale_key), NOT NULL | ด้านที่คำนวณ เช่น emotional, sdq_total |
| score | NUMERIC(6,2) | NOT NULL | คะแนน |
| result_level | VARCHAR(20) | NOT NULL | ผลแปลตามเกณฑ์ ณ เวลาคำนวณ |
| computed_at | TIMESTAMPTZ | NOT NULL | เวลาคำนวณ |
| reviewed_by | INTEGER | **FK → app_user** | ครูผู้ทบทวน |
| reviewed_at | TIMESTAMPTZ |  | เวลาทบทวน |

### การติดตามและช่วยเหลือนักเรียน

#### 30. SupportCase

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| case_id | UUID | PK | รหัส |
| student_id | INTEGER | **FK → student, NOT NULL** | นักเรียน (มีหลายกรณีพร้อมกันได้) |
| owner_teacher_id | INTEGER | **FK → app_user, NOT NULL** | ครูผู้รับผิดชอบ |
| dimension_id | SMALLINT | FK → ScreeningDimension, NOT NULL | ประเภทปัญหา |
| previous_case_id | UUID | FK → SupportCase | กรณีเดิมของปัญหาเดียวกัน |
| urgency | ENUM case_urgency | NOT NULL | normal ปกติ, urgent เร่งด่วน, very_urgent เร่งด่วนมาก |
| opened_at | TIMESTAMPTZ | NOT NULL | เวลาเปิด |
| closed_at | TIMESTAMPTZ |  | เวลาปิด (ว่าง = เปิดอยู่) |
| closing_summary | TEXT |  | ผลสรุป |
| plan_issue | TEXT |  | ประเด็นที่พบ |
| plan_goal | TEXT |  | เป้าหมาย |
| plan_approach | TEXT |  | แนวทางช่วยเหลือ |
| plan_created_by | INTEGER | **FK → app_user** | ผู้ทำแผน |
| plan_created_at | TIMESTAMPTZ |  | เวลาทำแผน (ว่าง = ยังไม่มีแผน) |

#### 31. CaseSource

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| source_id | UUID | PK | รหัส |
| case_id | UUID | FK → SupportCase, NOT NULL | กรณี |
| screening_id | UUID | FK → Screening | ที่มาจากการคัดกรอง |
| watch_id | UUID | FK → StudentWatch | ที่มาจากการเฝ้าระวัง |
| assessment_result_id | UUID | FK → AssessmentResult | ที่มาจากผลประเมิน |
| characteristic_eval_id | UUID | FK → CharacteristicEvaluation | ที่มาจากการประเมินคุณลักษณะ |
| home_visit_id | UUID | FK → HomeVisit | ที่มาจากผลเยี่ยมบ้าน |
| behavior_entry_id | UUID | FK → BehaviorEntry | บันทึกพฤติกรรมตามกฎส่งต่อ |
| teacher_note | TEXT |  | เหตุผลที่ครูเปิดกรณีเอง |
| linked_at | TIMESTAMPTZ | NOT NULL | เวลาเชื่อม |

#### 32. CaseActivity

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| activity_id | UUID | PK | รหัส |
| case_id | UUID | FK → SupportCase, UNIQUE (case_id) เฉพาะการติดตามที่ยังรอผล, NOT NULL | กรณี |
| activity_type | VARCHAR(30) | NOT NULL | ประเภทกิจกรรม เช่น ติดตาม ส่งต่อ |
| description | TEXT | NOT NULL | รายละเอียด ผลติดตาม หรือสรุปการส่งต่อ |
| activity_date | DATE |  | วันที่ทำ |
| due_on | DATE |  | วันติดตาม (เฉพาะการติดตาม) |
| status | ENUM case_activity_status | NOT NULL | สถานะกิจกรรมช่วยเหลือและเอกสารส่งต่อ (ค่าดูตารางท้ายส่วน) |
| completed_at | TIMESTAMPTZ |  | เวลาบันทึกผลติดตาม |
| file_id | UUID | FK → FileObject, UNIQUE | ไฟล์เอกสารส่งต่อ (เฉพาะเอกสารส่งต่อ) |
| reviewed_by | INTEGER | **FK → app_user** | ครูผู้ตรวจเอกสารส่งต่อ |
| submitted_at | TIMESTAMPTZ |  | เวลาส่งเอกสารให้แอดมิน |
| custodian_id | INTEGER | **FK → app_user** | แอดมินที่เก็บรักษาเอกสาร |
| recorded_by | INTEGER | **FK → app_user, NOT NULL** | ผู้บันทึก |
| recorded_at | TIMESTAMPTZ | NOT NULL | เวลาบันทึก (เอกสารส่งต่อ = เวลาสร้างเอกสาร) |

### คุณลักษณะอันพึงประสงค์

#### 33. DesirableCharacteristic

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| characteristic_id | SMALLINT | PK | รหัสคุณลักษณะ |

#### 34. CharacteristicRound

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| round_id | UUID | PK | รหัสรอบการประเมิน |
| term_id | INTEGER | **FK → semester, UNIQUE, NOT NULL** | ภาคเรียน (1 ภาคเรียนมี 1 รอบ) |
| summary_method | ENUM summary_method | NOT NULL | วิธีสรุปผลรวมมี count_rule นับจำนวนข้อตามเกณฑ์, lowest ใช้ระดับต่ำสุด, mode ใช้ระดับที่พบมากสุด |
| criteria | JSONB | NOT NULL | เกณฑ์รายข้อ รายระดับ (8 ข้อ $`\times`$ 4 ระดับ) |
| summary_rules | JSONB |  | กฎสรุปผลรวม (ใช้เมื่อสรุปแบบนับจำนวนข้อ) |
| submit_deadline | DATE |  | วันปิดส่งผล |
| activated_by | INTEGER | **FK → app_user** | ผู้เปิดใช้ |
| activated_at | TIMESTAMPTZ |  | เวลาเปิดใช้ (ว่าง = ร่าง) |
| updated_by | INTEGER | **FK → app_user, NOT NULL** | ผู้แก้ |
| updated_at | TIMESTAMPTZ | NOT NULL | เวลาแก้ |

#### 35. CharacteristicEvaluation

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| eval_id | UUID | PK | รหัสผลการประเมิน |
| round_id | UUID | FK → CharacteristicRound, UNIQUE (round_id, student_id, attempt_no), UNIQUE (round_id, student_id) เฉพาะฉบับร่าง, NOT NULL | รอบ |
| student_id | INTEGER | **FK → student, UNIQUE (round_id, student_id, attempt_no), UNIQUE (round_id, student_id) เฉพาะฉบับร่าง, NOT NULL** | นักเรียน |
| attempt_no | SMALLINT | UNIQUE (round_id, student_id, attempt_no), NOT NULL | ครั้งที่ประเมิน (2 ขึ้นไป = ประเมินซ้ำ) |
| evaluated_by | INTEGER | **FK → app_user, NOT NULL** | ครูผู้ประเมิน |
| overall_level | ENUM characteristic_level |  | ผลรวม: fail ไม่ผ่าน, pass ผ่าน, good ดี, excellent ดีเยี่ยม |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาสร้าง |
| updated_at | TIMESTAMPTZ | NOT NULL | แก้ล่าสุด |
| submitted_at | TIMESTAMPTZ |  | เวลาส่ง (ว่าง = ร่าง) |

#### 36. CharacteristicEvalItem

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| eval_item_id | UUID | PK | รหัสผลรายข้อ |
| eval_id | UUID | FK → CharacteristicEvaluation, UNIQUE (eval_id, characteristic_id), NOT NULL | การประเมิน |
| characteristic_id | SMALLINT | FK → DesirableCharacteristic, UNIQUE (eval_id, characteristic_id), NOT NULL | ข้อ |
| level_code | ENUM characteristic_level |  | ระดับของข้อมี fail ไม่ผ่าน, pass ผ่าน, good ดี, excellent ดีเยี่ยม (ว่าง = ยังเป็นร่าง) |
| note | TEXT |  | หมายเหตุ |

### บัตรนักเรียนและเอกสาร ปพ.3–7

#### 37. StudentCard

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| card_id | UUID | PK | รหัส |
| student_id | INTEGER | **FK → student, UNIQUE (student_id) เฉพาะบัตรที่ใช้งานได้, NOT NULL** | นักเรียน |
| job_id | UUID | FK → GenerationJob, NOT NULL | งานสร้างบัตร |
| card_no | VARCHAR(20) | UNIQUE, NOT NULL | เลขบัตร |
| qr_token | VARCHAR(64) | UNIQUE, NOT NULL | ค่าสุ่มใน QR code |
| student_code | VARCHAR(20) | NOT NULL | รหัสนักเรียน ณ วันออกบัตร |
| prefix | VARCHAR(20) | NOT NULL | คำนำหน้า ณ วันออกบัตร |
| first_name | VARCHAR(100) | NOT NULL | ชื่อ ณ วันออกบัตร |
| last_name | VARCHAR(100) | NOT NULL | นามสกุล ณ วันออกบัตร |
| classroom_label | VARCHAR(20) | NOT NULL | ห้อง ณ วันออกบัตร |
| academic_year | SMALLINT | **FK → academic_year, NOT NULL** | ปีการศึกษา |
| photo_file_id | UUID | FK → FileObject, NOT NULL | รูปบนบัตร ณ วันออกบัตร |
| issued_at | TIMESTAMPTZ | NOT NULL | เวลาออกบัตร |
| expires_on | DATE | NOT NULL | วันหมดอายุ |
| replaces_card_id | UUID | FK → StudentCard, UNIQUE | บัตรเดิมที่ถูกแทน (มีค่า = บัตรทดแทน) |
| replace_reason | TEXT |  | เหตุผลที่ออกบัตรทดแทน |
| revoked_at | TIMESTAMPTZ |  | เวลายกเลิก (ว่าง = ใช้งานได้) |
| printed_at | TIMESTAMPTZ |  | เวลาพิมพ์ |
| printed_by | INTEGER | **FK → app_user** | ผู้พิมพ์ |
| delivered_at | TIMESTAMPTZ |  | เวลามอบบัตร |
| delivered_by | INTEGER | **FK → app_user** | ผู้มอบ |

#### 38. DocumentType

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| doc_type_code | VARCHAR(5) | PK | รหัสเอกสาร PP3–PP7 (ปพ.3–7) |
| name | VARCHAR(100) | NOT NULL | ชื่อเอกสาร |
| scope_level | ENUM document_scope | NOT NULL | ขอบเขต: student รายนักเรียน, classroom รายห้อง, cohort ทั้งรุ่น |
| requires_request | BOOLEAN | NOT NULL | ต้องมีคำขอก่อน (ปพ.7) |
| return_to_requester | BOOLEAN | NOT NULL | ส่งกลับให้ครูผู้ขอ |
| signer_titles | TEXT\[\] | NOT NULL | ตำแหน่งผู้ลงนามตามลำดับ |

#### 39. DocumentLayoutVersion

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| layout_id | UUID | PK | รหัสรูปแบบ |
| doc_type_code | VARCHAR(5) | FK → DocumentType, UNIQUE (doc_type_code, version_no), NOT NULL | ประเภทเอกสาร |
| version_no | SMALLINT | UNIQUE (doc_type_code, version_no), NOT NULL | เวอร์ชันของรูปแบบ |
| config | JSONB | NOT NULL | ช่องที่ซ่อน ข้อความหัวท้าย ช่องลงนาม |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ผู้ตั้งค่า |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาบันทึก |

#### 40. DocumentRequest

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| request_id | UUID | PK | รหัส |
| doc_type_code | VARCHAR(5) | FK → DocumentType, NOT NULL | ประเภท |
| student_id | INTEGER | **FK → student, NOT NULL** | นักเรียน |
| requested_by | INTEGER | **FK → app_user, NOT NULL** | ครูผู้ขอ |
| requested_at | TIMESTAMPTZ | NOT NULL | เวลาขอ |
| status | ENUM document_request_status | NOT NULL | pending รอรับ, accepted รับแล้ว, completed จัดทำเสร็จ, returned ส่งกลับครูแล้ว |
| handled_by | INTEGER | **FK → app_user** | แอดมินผู้รับคำขอ |
| accepted_at | TIMESTAMPTZ |  | เวลารับ |
| returned_at | TIMESTAMPTZ |  | เวลาส่งกลับให้ครู |

#### 41. EducationDocument

| Column | Type | Constraint | Description |
| --- | --- | --- | --- |
| document_id | UUID | PK | รหัสฉบับ |
| doc_type_code | VARCHAR(5) | FK → DocumentType, NOT NULL | ประเภท |
| academic_year | SMALLINT | **FK → academic_year, NOT NULL** | ปีการศึกษา |
| term_id | INTEGER | **FK → semester** | ภาคเรียน |
| student_id | INTEGER | **FK → student** | นักเรียน (เอกสารรายคน) |
| classroom_id | INTEGER | **FK → classroom** | ห้อง (เอกสารรายห้อง) |
| version_no | SMALLINT | UNIQUE (doc_type_code, academic_year, term_id, student_id, classroom_id, version_no), NOT NULL | ฉบับที่ (ของขอบเขตเดียวกัน) |
| doc_no | VARCHAR(30) |  | เลขที่เอกสาร |
| job_id | UUID | FK → GenerationJob, NOT NULL | งานที่สร้างเอกสาร |
| layout_id | UUID | FK → DocumentLayoutVersion | รูปแบบที่ใช้ (ว่าง = มาตรฐาน) |
| file_id | UUID | FK → FileObject, UNIQUE, NOT NULL | ไฟล์ |
| status | ENUM education_document_status | NOT NULL | printed พิมพ์แล้ว, signed ลงนามแล้ว, delivered ส่งมอบแล้ว, superseded ถูกแทนที่ |
| signatures | JSONB |  | ข้อมูลการลงนามแต่ละตำแหน่ง |
| created_by | INTEGER | **FK → app_user, NOT NULL** | ผู้จัดทำ |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาจัดทำ |
| delivered_at | TIMESTAMPTZ |  | เวลาส่งมอบ |
| delivered_by | INTEGER | **FK → app_user** | ผู้ส่งมอบ |
