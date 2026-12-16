# Data Dictionary ทีม C · schema `care` (ระบบดูแลช่วยเหลือนักเรียน) — ฉบับย่อ: ส่วนที่อ้างทีม B

**อัปเดตล่าสุด:** 2026-12-15 · ต้นทาง: `materials/wiki/books/team-c-final-proj1.md บท การออกแบบฐานข้อมูล` บันทึกล่าสุด 2026-11-14 18:40

> **ฉบับย่อ** · เก็บแค่ที่ทีม B ต้องรู้: (1) คอลัมน์ FK ที่ชี้มาตาราง `registry` ของเรา (2) คอลัมน์ครบของตารางที่ยังชนกับเรา
> อยากดูทุกตารางทุกคอลัมน์ → ฉบับเต็ม `data-dict-team-c.md` · ไฟล์ต้นทางของทีม: `materials/wiki/books/team-c-final-proj1.md บท การออกแบบฐานข้อมูล`
> สร้างด้วย `materials/tools/erd-overview/build_team_dicts.py` เมื่อ 2026-12-15 · **ห้ามแก้มือ** · ทีมนี้แก้ตาราง → ส่งไฟล์ใหม่มาที่ `materials/raw/erd/from-team-c/` แล้วรันสคริปต์ (ดู `README.md`)

> ทีม C ยังไม่ได้ส่ง data dict แยก ไฟล์นี้อ่านจากเล่ม proj1 ของทีม C · ทีม C ใช้ชื่อตารางแบบ PascalCase และ PK เป็น UUID (ต่างจากข้อตกลงของเรา ยังไม่ได้คุย)

ทีม C มี 41 ตาราง · 27 ตารางมี FK มาหาเรา รวม 70 คอลัมน์ · ตารางที่ชนกับเรา **ยังไม่ได้ตกลง 5 คู่** (หัวข้อ 3)

## 1. ตารางของเราที่ทีม C อ้าง

| ตาราง registry | จำนวนคอลัมน์ที่อ้าง | อ้างจาก |
|---|---|---|
| `app_user` | 41 | `TeacherResponsibility.teacher_id`, `ParentStudentLink.parent_id`, `Notification.recipient_id`, `FileObject.uploaded_by`, `GenerationJob.created_by`, `ChangeLog.changed_by`, `HomeVisitPeriod.created_by`, `HomeVisit.teacher_id`, `HomeVisit.contact_updated_by`, `HomeVisit.result_recorded_by`, `HomeVisit.verify_responded_by`, `HomeVisitAppointment.created_by`, `HomeVisitAppointment.decided_by`, `HomeVisitAppointment.confirmed_by`, `RegistryCorrectionRequest.requested_by`, `Screening.teacher_id`, `ScreeningItemAnswer.answered_by`, `RuleSetVersion.created_by`, `RuleSetVersion.published_by`, `StudentWatch.kept_by`, `StudentWatch.released_by`, `BehaviorEntry.recorded_by`, `BehaviorEntry.cancelled_by`, `AssessmentRound.created_by`, `AssessmentAssignment.respondent_id`, `AssessmentResult.reviewed_by`, `SupportCase.owner_teacher_id`, `SupportCase.plan_created_by`, `CaseActivity.reviewed_by`, `CaseActivity.custodian_id`, `CaseActivity.recorded_by`, `CharacteristicRound.activated_by`, `CharacteristicRound.updated_by`, `CharacteristicEvaluation.evaluated_by`, `StudentCard.printed_by`, `StudentCard.delivered_by`, `DocumentLayoutVersion.created_by`, `DocumentRequest.requested_by`, `DocumentRequest.handled_by`, `EducationDocument.created_by`, `EducationDocument.delivered_by` |
| `student` | 14 | `TeacherResponsibility.student_id`, `ParentStudentLink.student_id`, `GenerationJob.student_id`, `GenerationJobItem.student_id`, `HomeVisit.student_id`, `Screening.student_id`, `StudentWatch.student_id`, `BehaviorEntry.student_id`, `AssessmentAssignment.student_id`, `SupportCase.student_id`, `CharacteristicEvaluation.student_id`, `StudentCard.student_id`, `DocumentRequest.student_id`, `EducationDocument.student_id` |
| `semester` | 8 | `TeacherResponsibility.term_id`, `GenerationJob.term_id`, `HomeVisitPeriod.term_id`, `HomeVisit.term_id`, `Screening.term_id`, `AssessmentRound.term_id`, `CharacteristicRound.term_id`, `EducationDocument.term_id` |
| `academic_year` | 5 | `GenerationJob.academic_year`, `RuleSetVersion.academic_year`, `StudentWatch.academic_year`, `StudentCard.academic_year`, `EducationDocument.academic_year` |
| `classroom` | 2 | `GenerationJob.classroom_id`, `EducationDocument.classroom_id` |

หมายเหตุ: ทีม C เรียกภาคเรียนว่า `term_id` (FK → `semester`) · อ้างครูผ่าน `app_user` ไม่ใช่ `employee`

## 2. คอลัมน์ FK ของทีม C ที่ชี้มาหาเรา (เรียงตามส่วนของทีม C)

### ข้อมูลร่วมของระบบ

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `TeacherResponsibility` | teacher_id | INTEGER | FK → app_user, UNIQUE (teacher_id, student_id, term_id), NOT NULL | ครูที่ปรึกษา |
| `TeacherResponsibility` | student_id | INTEGER | FK → student, UNIQUE (teacher_id, student_id, term_id), NOT NULL | นักเรียนที่รับผิดชอบ |
| `TeacherResponsibility` | term_id | INTEGER | FK → semester, UNIQUE (teacher_id, student_id, term_id), NOT NULL | ภาคเรียน |
| `ParentStudentLink` | parent_id | INTEGER | FK → app_user, UNIQUE (parent_id, student_id), NOT NULL | บัญชีผู้ปกครอง |
| `ParentStudentLink` | student_id | INTEGER | FK → student, UNIQUE (parent_id, student_id), UNIQUE (student_id) เฉพาะผู้ปกครองหลัก, NOT NULL | นักเรียนที่ดูแล |
| `Notification` | recipient_id | INTEGER | FK → app_user, NOT NULL | ผู้รับ |
| `FileObject` | uploaded_by | INTEGER | FK → app_user | ผู้อัปโหลด (ระบบสร้าง = ว่าง) |
| `GenerationJob` | academic_year | SMALLINT | FK → academic_year | ปีการศึกษา (เฉพาะ ปพ.) |
| `GenerationJob` | term_id | INTEGER | FK → semester | ภาคเรียน (เฉพาะรายงาน) |
| `GenerationJob` | classroom_id | INTEGER | FK → classroom | ห้อง |
| `GenerationJob` | student_id | INTEGER | FK → student | นักเรียน (เฉพาะสรุปรายคน) |
| `GenerationJob` | created_by | INTEGER | FK → app_user, NOT NULL | ผู้สร้างหรือผู้ส่งออก |
| `GenerationJobItem` | student_id | INTEGER | FK → student, UNIQUE (job_id, student_id), NOT NULL | นักเรียนที่เลือก |
| `ChangeLog` | changed_by | INTEGER | FK → app_user, NOT NULL | ผู้แก้ |

### การเยี่ยมบ้าน

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `HomeVisitPeriod` | term_id | INTEGER | FK → semester, UNIQUE, NOT NULL | ภาคเรียน |
| `HomeVisitPeriod` | created_by | INTEGER | FK → app_user, NOT NULL | ผู้ตั้งค่า |
| `HomeVisit` | student_id | INTEGER | FK → student, UNIQUE (student_id, term_id), NOT NULL | นักเรียน |
| `HomeVisit` | term_id | INTEGER | FK → semester, UNIQUE (student_id, term_id), NOT NULL | ภาคเรียน |
| `HomeVisit` | teacher_id | INTEGER | FK → app_user, NOT NULL | ครูผู้เยี่ยม |
| `HomeVisit` | contact_updated_by | INTEGER | FK → app_user | ผู้แก้ข้อมูลติดต่อหรือวันที่สะดวก |
| `HomeVisit` | result_recorded_by | INTEGER | FK → app_user | ผู้บันทึกผลเยี่ยมบ้าน |
| `HomeVisit` | verify_responded_by | INTEGER | FK → app_user | ผู้ตอบ |
| `HomeVisitAppointment` | created_by | INTEGER | FK → app_user, NOT NULL | ครูผู้นัด หรือผู้ขอเลื่อน |
| `HomeVisitAppointment` | decided_by | INTEGER | FK → app_user | ครูที่อนุมัติหรือปฏิเสธคำขอ |
| `HomeVisitAppointment` | confirmed_by | INTEGER | FK → app_user | ผู้ยืนยันนัด (ว่าง = ระบบยืนยันให้) |
| `RegistryCorrectionRequest` | requested_by | INTEGER | FK → app_user, NOT NULL | ครูผู้ขอ |

### การคัดกรองนักเรียน

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `Screening` | student_id | INTEGER | FK → student, UNIQUE (student_id, term_id), NOT NULL | นักเรียน |
| `Screening` | term_id | INTEGER | FK → semester, UNIQUE (student_id, term_id), NOT NULL | ภาคเรียน |
| `Screening` | teacher_id | INTEGER | FK → app_user, NOT NULL | ครูผู้คัดกรอง |
| `ScreeningItemAnswer` | answered_by | INTEGER | FK → app_user | ผู้ตอบ |

### พฤติกรรมและคะแนนความประพฤติ

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `RuleSetVersion` | academic_year | SMALLINT | FK → academic_year, UNIQUE (academic_year, version_no), UNIQUE (academic_year) เฉพาะฉบับร่าง, NOT NULL | ปีการศึกษา |
| `RuleSetVersion` | created_by | INTEGER | FK → app_user, NOT NULL | ผู้สร้าง |
| `RuleSetVersion` | published_by | INTEGER | FK → app_user | ผู้เผยแพร่ |
| `StudentWatch` | student_id | INTEGER | FK → student, UNIQUE (student_id, academic_year) เฉพาะที่ยังไม่พ้นเฝ้าระวัง, NOT NULL | นักเรียน |
| `StudentWatch` | academic_year | SMALLINT | FK → academic_year, UNIQUE (student_id, academic_year) เฉพาะที่ยังไม่พ้นเฝ้าระวัง, NOT NULL | ปีการศึกษา |
| `StudentWatch` | kept_by | INTEGER | FK → app_user | ครูที่ปรึกษาที่เลือกคงสถานะล่าสุด |
| `StudentWatch` | released_by | INTEGER | FK → app_user | ผู้ยืนยันพ้น |
| `BehaviorEntry` | student_id | INTEGER | FK → student, NOT NULL | นักเรียน |
| `BehaviorEntry` | recorded_by | INTEGER | FK → app_user, NOT NULL | ผู้บันทึก |
| `BehaviorEntry` | cancelled_by | INTEGER | FK → app_user | ผู้ยกเลิก |

### แบบประเมิน SDQ / EQ / 9S Plus

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `AssessmentRound` | term_id | INTEGER | FK → semester, NOT NULL | ภาคเรียน |
| `AssessmentRound` | created_by | INTEGER | FK → app_user, NOT NULL | ผู้สร้าง |
| `AssessmentAssignment` | student_id | INTEGER | FK → student, UNIQUE (round_id, student_id, respondent_role), NOT NULL | นักเรียนที่ถูกประเมิน |
| `AssessmentAssignment` | respondent_id | INTEGER | FK → app_user, NOT NULL | ผู้ตอบ |
| `AssessmentResult` | reviewed_by | INTEGER | FK → app_user | ครูผู้ทบทวน |

### การติดตามและช่วยเหลือนักเรียน

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `SupportCase` | student_id | INTEGER | FK → student, NOT NULL | นักเรียน (มีหลายกรณีพร้อมกันได้) |
| `SupportCase` | owner_teacher_id | INTEGER | FK → app_user, NOT NULL | ครูผู้รับผิดชอบ |
| `SupportCase` | plan_created_by | INTEGER | FK → app_user | ผู้ทำแผน |
| `CaseActivity` | reviewed_by | INTEGER | FK → app_user | ครูผู้ตรวจเอกสารส่งต่อ |
| `CaseActivity` | custodian_id | INTEGER | FK → app_user | แอดมินที่เก็บรักษาเอกสาร |
| `CaseActivity` | recorded_by | INTEGER | FK → app_user, NOT NULL | ผู้บันทึก |

### คุณลักษณะอันพึงประสงค์

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `CharacteristicRound` | term_id | INTEGER | FK → semester, UNIQUE, NOT NULL | ภาคเรียน (1 ภาคเรียนมี 1 รอบ) |
| `CharacteristicRound` | activated_by | INTEGER | FK → app_user | ผู้เปิดใช้ |
| `CharacteristicRound` | updated_by | INTEGER | FK → app_user, NOT NULL | ผู้แก้ |
| `CharacteristicEvaluation` | student_id | INTEGER | FK → student, UNIQUE (round_id, student_id, attempt_no), UNIQUE (round_id, student_id) เฉพาะฉบับร่าง, NOT NULL | นักเรียน |
| `CharacteristicEvaluation` | evaluated_by | INTEGER | FK → app_user, NOT NULL | ครูผู้ประเมิน |

### บัตรนักเรียนและเอกสาร ปพ.3–7

| ตาราง | ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|---|
| `StudentCard` | student_id | INTEGER | FK → student, UNIQUE (student_id) เฉพาะบัตรที่ใช้งานได้, NOT NULL | นักเรียน |
| `StudentCard` | academic_year | SMALLINT | FK → academic_year, NOT NULL | ปีการศึกษา |
| `StudentCard` | printed_by | INTEGER | FK → app_user | ผู้พิมพ์ |
| `StudentCard` | delivered_by | INTEGER | FK → app_user | ผู้มอบ |
| `DocumentLayoutVersion` | created_by | INTEGER | FK → app_user, NOT NULL | ผู้ตั้งค่า |
| `DocumentRequest` | student_id | INTEGER | FK → student, NOT NULL | นักเรียน |
| `DocumentRequest` | requested_by | INTEGER | FK → app_user, NOT NULL | ครูผู้ขอ |
| `DocumentRequest` | handled_by | INTEGER | FK → app_user | แอดมินผู้รับคำขอ |
| `EducationDocument` | academic_year | SMALLINT | FK → academic_year, NOT NULL | ปีการศึกษา |
| `EducationDocument` | term_id | INTEGER | FK → semester | ภาคเรียน |
| `EducationDocument` | student_id | INTEGER | FK → student | นักเรียน (เอกสารรายคน) |
| `EducationDocument` | classroom_id | INTEGER | FK → classroom | ห้อง (เอกสารรายห้อง) |
| `EducationDocument` | created_by | INTEGER | FK → app_user, NOT NULL | ผู้จัดทำ |
| `EducationDocument` | delivered_by | INTEGER | FK → app_user | ผู้ส่งมอบ |

## 3. ⚠️ ตารางที่ยังชนกับเรา (คอลัมน์ครบ ไว้เทียบตอนตกลง)

แต่ละคู่มีเส้นดำโยงกันในผัง `materials/wiki/erd-overview-3-teams.drawio` · ตกลงได้แล้ว → แก้ป้ายในผัง ER v3 · ลบเส้นดำ · ลบคู่นั้นออกจาก `C_CONFLICT` ในสคริปต์

### `TeacherResponsibility` ↔ `classroom_homeroom_teacher` ของเรา

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `classroom_homeroom_teacher` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|
| responsibility_id | UUID | PK | รหัสการมอบหมาย |
| teacher_id | INTEGER | FK → app_user, UNIQUE (teacher_id, student_id, term_id), NOT NULL | ครูที่ปรึกษา |
| student_id | INTEGER | FK → student, UNIQUE (teacher_id, student_id, term_id), NOT NULL | นักเรียนที่รับผิดชอบ |
| term_id | INTEGER | FK → semester, UNIQUE (teacher_id, student_id, term_id), NOT NULL | ภาคเรียน |

### `ParentStudentLink` ↔ `student_guardian` ของเรา

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `student_guardian` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|
| link_id | UUID | PK | รหัสการเชื่อมบัญชี |
| parent_id | INTEGER | FK → app_user, UNIQUE (parent_id, student_id), NOT NULL | บัญชีผู้ปกครอง |
| student_id | INTEGER | FK → student, UNIQUE (parent_id, student_id), UNIQUE (student_id) เฉพาะผู้ปกครองหลัก, NOT NULL | นักเรียนที่ดูแล |
| is_primary | BOOLEAN | NOT NULL | ผู้ปกครองหลัก (ตอบแบบประเมินฝั่งผู้ปกครอง) |
| linked_at | TIMESTAMPTZ | NOT NULL | วันที่เชื่อมบัญชี |

### `Notification` ↔ `email_template` ของเรา

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `email_template` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|
| notification_id | UUID | PK | รหัสการแจ้งเตือน |
| recipient_id | INTEGER | FK → app_user, NOT NULL | ผู้รับ |
| event_type | VARCHAR(50) | NOT NULL | เรื่องที่แจ้ง เช่น เลยกำหนดติดตาม |
| entity_id | UUID | NOT NULL | รหัสข้อมูลที่แจ้ง ใช้ทำลิงก์ |
| created_at | TIMESTAMPTZ | NOT NULL | เวลาแจ้ง |
| read_at | TIMESTAMPTZ |  | เวลาที่เปิดอ่าน (ว่าง = ยังไม่อ่าน) |
| email_status | ENUM email_status |  | queued รอส่ง, sent ส่งแล้ว, failed ส่งไม่สำเร็จ (ว่าง = ไม่ส่งอีเมล) |
| email_sent_at | TIMESTAMPTZ | มีค่าเมื่อ email_status = “sent” เท่านั้น | เวลาที่ส่งอีเมลสำเร็จ |

### `FileObject` ↔ `student_document` ของเรา

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `student_document` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|
| file_id | UUID | PK | รหัสไฟล์ |
| bucket | VARCHAR(63) | UNIQUE (bucket, object_key), NOT NULL | ที่เก็บไฟล์ใน MinIO |
| object_key | VARCHAR(500) | UNIQUE (bucket, object_key), NOT NULL | ที่อยู่ไฟล์ |
| file_name | VARCHAR(255) | NOT NULL | ชื่อไฟล์เดิม |
| content_type | VARCHAR(100) | NOT NULL | ชนิดไฟล์ เช่น image/jpeg |
| size_bytes | BIGINT | NOT NULL | ขนาดไฟล์ |
| uploaded_by | INTEGER | FK → app_user | ผู้อัปโหลด (ระบบสร้าง = ว่าง) |
| uploaded_at | TIMESTAMPTZ | NOT NULL | เวลาอัปโหลด |
| result_item_id | UUID | FK → VisitResultItem | หลักฐานของหัวข้อเยี่ยมบ้าน |
| behavior_entry_id | UUID | FK → BehaviorEntry | หลักฐานของบันทึกพฤติกรรม |

### `ChangeLog` ↔ `activity_log` ของเรา

> ⚠️ **ยังไม่เคลียร์:** ซ้ำกับ `activity_log` ในไฟล์ `data-dict-team-b.md` · ยังไม่ได้ตกลงว่าจะใช้ของใคร

| ฟิลด์ | ชนิด | ข้อจำกัด | คำอธิบาย |
|---|---|---|---|
| change_id | UUID | PK | รหัสประวัติ |
| entity_type | ENUM change_entity_type | NOT NULL | ชนิดข้อมูลที่แก้ เช่น เยี่ยมบ้าน คัดกรอง พฤติกรรม |
| entity_id | UUID | NOT NULL | รหัสแถวที่ถูกแก้ |
| field | VARCHAR(60) | NOT NULL | สิ่งที่แก้ เช่น topic:3 |
| action | ENUM change_action | NOT NULL | edit แก้ไข, cancel ยกเลิก |
| old_value | TEXT |  | ค่าเดิม |
| new_value | TEXT |  | ค่าใหม่ |
| changed_by | INTEGER | FK → app_user, NOT NULL | ผู้แก้ |
| changed_at | TIMESTAMPTZ | NOT NULL | เวลาแก้ |
