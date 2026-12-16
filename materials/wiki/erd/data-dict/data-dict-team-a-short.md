# Data Dictionary ทีม A · schema `academic` (ระบบงานวิชาการ) — ฉบับย่อ: ส่วนที่อ้างทีม B

**อัปเดตล่าสุด:** 2026-12-15 · ต้นทาง: `materials/raw/erd/from-team-a/data-dict-academic.md` บันทึกล่าสุด 2026-12-13 23:17

> **ฉบับย่อ** · เก็บแค่ที่ทีม B ต้องรู้: (1) คอลัมน์ FK ที่ชี้มาตาราง `registry` ของเรา (2) คอลัมน์ครบของตารางที่ยังชนกับเรา
> อยากดูทุกตารางทุกคอลัมน์ → ฉบับเต็ม `data-dict-team-a.md` · ไฟล์ต้นทางของทีม: `materials/raw/erd/from-team-a/data-dict-academic.md`
> สร้างด้วย `materials/tools/erd-overview/build_team_dicts.py` เมื่อ 2026-12-15 · **ห้ามแก้มือ** · ทีมนี้แก้ตาราง → ส่งไฟล์ใหม่มาที่ `materials/raw/erd/from-team-a/` แล้วรันสคริปต์ (ดู `README.md`)

ทีม A มี 50 ตาราง · 36 ตารางมี FK มาหาเรา รวม 60 คอลัมน์ · ตารางที่ชนกับเรา: **ไม่มีแล้ว** (merge ครบ ใช้ตารางทีม B เป็นหลัก)

## 1. ตารางของเราที่ทีม A อ้าง

| ตาราง registry | จำนวนคอลัมน์ที่อ้าง | อ้างจาก |
|---|---|---|
| `app_user` | 24 | `curriculum.published_by`, `curriculum.updated_by`, `assessment_item.created_by`, `student_score.updated_by`, `student_trait_score.updated_by`, `grading_policy.created_by`, `remedial_attempt.recorded_by`, `activity_result.updated_by`, `grade_submission.submitted_by`, `grade_submission.reviewer_id`, `review_note.created_by`, `unlock_request.requested_by`, `unlock_request.decided_by`, `grade_change_log.changed_by`, `timetable_version.created_by`, `timetable_version.published_by`, `teacher_unavailability.entered_by`, `teacher_unavailability.decided_by`, `schedule_change_request.requested_by`, `schedule_change_request.decided_by`, `timetable_history.actor_id`, `notification.recipient_user_id`, `attendance_session.checked_by`, `ms_waiver.recorded_by` |
| `employee` | 8 | `teacher_learning_area.employee_id`, `class_subject_teacher.employee_id`, `teaching_group.advisor_id`, `teacher_subject.employee_id`, `locked_activity_teacher.employee_id`, `teacher_condition.employee_id`, `timetable_entry_teacher.employee_id`, `teacher_unavailability.employee_id` |
| `student` | 8 | `student_enrollment.student_id`, `student_score.student_id`, `student_trait_score.student_id`, `student_subject_result.student_id`, `activity_result.student_id`, `review_note.student_id`, `grade_change_log.student_id`, `attendance_record.student_id` |
| `semester` | 6 | `semester_setting.semester_id`, `class_subject.semester_id`, `teaching_group.semester_id`, `timetable_version.semester_id`, `teacher_unavailability.semester_id`, `timetable_history.semester_id` |
| `education_level` | 4 | `subject_grade_level.education_level_id`, `study_plan.education_level_id`, `time_structure_grade_level.education_level_id`, `locked_activity.education_level_id` |
| `school_room` | 4 | `room_unavailability.school_room_id`, `timetable_entry.school_room_id`, `schedule_change_request.target_room_id`, `schedule_change_request.final_room_id` |
| `academic_year` | 2 | `curriculum.start_year`, `grading_policy.academic_year` |
| `education_stage` | 2 | `curriculum.education_stage_id`, `grading_policy.education_stage_id` |
| `study_program` | 1 | `study_plan.study_program_id` |
| `classroom` | 1 | `class_subject.classroom_id` |

## 2. คอลัมน์ FK ของทีม A ที่ชี้มาหาเรา (เรียงตามกลุ่มของทีม A)

### ข้อมูลหลัก

| ตาราง | ฟิลด์ | คีย์ | ชนิด | Null | คำอธิบาย |
|---|---|---|---|---|---|
| `teacher_learning_area` | employee_id | FK → registry.employee | INTEGER | N | ครู |
| `semester_setting` | semester_id | PK, FK → registry.semester | INTEGER | N | ภาคเรียน (1:1) |

### หลักสูตร

| ตาราง | ฟิลด์ | คีย์ | ชนิด | Null | คำอธิบาย |
|---|---|---|---|---|---|
| `subject_grade_level` | education_level_id | PK, FK → registry.education_level | INTEGER | N | ระดับชั้น |
| `curriculum` | start_year | FK → registry.academic_year | INTEGER | N | ปีการศึกษาที่เริ่มใช้ |
| `curriculum` | education_stage_id | FK → registry.education_stage | INTEGER | N | ม.ต้น / ม.ปลาย (เดิมคอลัมน์ `education_level` ค่า `lower_secondary` · `upper_secondary`) |
| `curriculum` | published_by | FK → registry.app_user | INTEGER | Y | ผู้ประกาศใช้ |
| `curriculum` | updated_by | FK → registry.app_user | INTEGER | Y | ผู้แก้ไขล่าสุด (หน้ารายการหลักสูตรแสดง "แก้ไขล่าสุดโดย") |
| `study_plan` | education_level_id | FK → registry.education_level | INTEGER | N | ระดับชั้น |
| `study_plan` | study_program_id | FK → registry.study_program | INTEGER | N | ประเภทแผนของ B ที่แผนนี้ตรงกับ |
| `class_subject` | classroom_id | FK → registry.classroom | INTEGER | N | ห้อง |
| `class_subject` | semester_id | FK → registry.semester | INTEGER | N | ภาคเรียน |
| `class_subject_teacher` | employee_id | FK → registry.employee | INTEGER | N | ครู |
| `teaching_group` | semester_id | FK → registry.semester | INTEGER | N | ภาคเรียน |
| `teaching_group` | advisor_id | FK → registry.employee | INTEGER | N | ครูที่ปรึกษา |
| `student_enrollment` | student_id | FK → registry.student | INTEGER | N | นักเรียน |

### บันทึกคะแนน

| ตาราง | ฟิลด์ | คีย์ | ชนิด | Null | คำอธิบาย |
|---|---|---|---|---|---|
| `assessment_item` | created_by | FK → registry.app_user | INTEGER | N | ผู้สร้าง |
| `student_score` | student_id | FK → registry.student | INTEGER | N | นักเรียน |
| `student_score` | updated_by | FK → registry.app_user | INTEGER | N | ผู้บันทึกล่าสุด (ครูหลักหรือครูร่วมสอน) |
| `student_trait_score` | student_id | FK → registry.student | INTEGER | N | นักเรียน |
| `student_trait_score` | updated_by | FK → registry.app_user | INTEGER | N | ผู้บันทึก |
| `grading_policy` | academic_year | FK → registry.academic_year | INTEGER | N | ปีการศึกษาที่เริ่มใช้ (ใช้ต่อไปจนมีชุดใหม่) |
| `grading_policy` | education_stage_id | FK → registry.education_stage | INTEGER | N | ม.ต้น / ม.ปลาย (เดิม `education_level` ค่า `lower_secondary` · `upper_secondary`) |
| `grading_policy` | created_by | FK → registry.app_user | INTEGER | N | ผู้กำหนด |
| `student_subject_result` | student_id | FK → registry.student | INTEGER | N | นักเรียน |
| `remedial_attempt` | recorded_by | FK → registry.app_user | INTEGER | Y | ผู้บันทึกผล |
| `activity_result` | student_id | FK → registry.student | INTEGER | N | นักเรียน (ต้องเป็นสมาชิกใน `student_enrollment`) |
| `activity_result` | updated_by | FK → registry.app_user | INTEGER | N | ผู้บันทึก |
| `grade_submission` | submitted_by | FK → registry.app_user | INTEGER | N | ผู้ส่ง (ครูหลัก หรือครูที่ปรึกษาชุมนุม) |
| `grade_submission` | reviewer_id | FK → registry.app_user | INTEGER | Y | ผู้ตรวจ |
| `review_note` | student_id | FK → registry.student | INTEGER | N | นักเรียน |
| `review_note` | created_by | FK → registry.app_user | INTEGER | N | ผู้ปักหมุด |
| `unlock_request` | requested_by | FK → registry.app_user | INTEGER | N | ผู้ขอ (ครูหลัก) |
| `unlock_request` | decided_by | FK → registry.app_user | INTEGER | Y | ผู้พิจารณา |
| `grade_change_log` | student_id | FK → registry.student | INTEGER | Y | NULL ถ้าเป็นการแก้โครงสร้าง |
| `grade_change_log` | changed_by | FK → registry.app_user | INTEGER | N | ผู้แก้ไข |

### ตารางสอน

| ตาราง | ฟิลด์ | คีย์ | ชนิด | Null | คำอธิบาย |
|---|---|---|---|---|---|
| `teacher_subject` | employee_id | PK, FK → registry.employee | INTEGER | N | ครู |
| `timetable_version` | semester_id | FK → registry.semester | INTEGER | N | ภาคเรียน |
| `timetable_version` | created_by | FK → registry.app_user | INTEGER | N | ผู้สร้าง |
| `timetable_version` | published_by | FK → registry.app_user | INTEGER | Y | ผู้เผยแพร่ |
| `time_structure_grade_level` | education_level_id | FK → registry.education_level | INTEGER | N | ระดับชั้น |
| `locked_activity` | education_level_id | FK → registry.education_level | INTEGER | Y | ระดับชั้น เมื่อ `scope = 'level'` |
| `locked_activity_teacher` | employee_id | PK, FK → registry.employee | INTEGER | N | ครู (ใช้เมื่อ `staff_mode = 'teachers'`) |
| `teacher_condition` | employee_id | PK, FK → registry.employee | INTEGER | N | ครู |
| `room_unavailability` | school_room_id | FK → registry.school_room | INTEGER | N | ห้อง |
| `timetable_entry` | school_room_id | FK → registry.school_room | INTEGER | Y | ห้องที่เรียน · NULL = ยังไม่กำหนด |
| `timetable_entry_teacher` | employee_id | PK, FK → registry.employee | INTEGER | N | ครู |
| `teacher_unavailability` | semester_id | FK → registry.semester | INTEGER | N | ภาคเรียน |
| `teacher_unavailability` | employee_id | FK → registry.employee | INTEGER | N | ครู |
| `teacher_unavailability` | entered_by | FK → registry.app_user | INTEGER | N | ผู้กรอก (ครูเอง หรือ admin กรอกแทน) |
| `teacher_unavailability` | decided_by | FK → registry.app_user | INTEGER | Y | ผู้พิจารณา |
| `schedule_change_request` | requested_by | FK → registry.app_user | INTEGER | N | ครูผู้ยื่น |
| `schedule_change_request` | target_room_id | FK → registry.school_room | INTEGER | Y | `room`: ห้องที่ขอใช้ |
| `schedule_change_request` | final_room_id | FK → registry.school_room | INTEGER | Y | `modified`: ห้องที่ admin เลือกแทน |
| `schedule_change_request` | decided_by | FK → registry.app_user | INTEGER | Y | ผู้พิจารณา |
| `timetable_history` | semester_id | FK → registry.semester | INTEGER | N | ภาคเรียน |
| `timetable_history` | actor_id | FK → registry.app_user | INTEGER | Y | ผู้ทำ · NULL = ระบบ |
| `notification` | recipient_user_id | FK → registry.app_user | INTEGER | Y | ผู้รับรายคน |

### เช็คชื่อ

| ตาราง | ฟิลด์ | คีย์ | ชนิด | Null | คำอธิบาย |
|---|---|---|---|---|---|
| `attendance_session` | checked_by | FK → registry.app_user | INTEGER | N | ผู้เช็คชื่อ |
| `attendance_record` | student_id | FK → registry.student | INTEGER | N | นักเรียน |
| `ms_waiver` | recorded_by | FK → registry.app_user | INTEGER | N | ครูผู้สอนที่บันทึก |
