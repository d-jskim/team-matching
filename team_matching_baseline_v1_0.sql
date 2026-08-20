BEGIN TRANSACTION;
CREATE TABLE preferences (
 student_id INTEGER PRIMARY KEY,
 preferred_student_id INTEGER,
 updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(student_id) REFERENCES students(id),
 FOREIGN KEY(preferred_student_id) REFERENCES students(id)
);
INSERT INTO "preferences" VALUES(1,2,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(2,1,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(3,4,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(4,3,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(5,6,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(6,9,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(7,8,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(8,2,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(9,10,'2026-08-20 07:30:49');
INSERT INTO "preferences" VALUES(10,NULL,'2026-08-20 07:30:49');
CREATE TABLE students (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 anonymous_number TEXT UNIQUE NOT NULL,
 name TEXT,
 email TEXT UNIQUE,
 pin_hash TEXT,
 major_name TEXT,
 job_title TEXT,
 career_keywords TEXT,
 python_level TEXT,
 ml_level TEXT,
 domain_1 TEXT,
 domain_2 TEXT,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO "students" VALUES(1,'1842','김민준','baseline01@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','컴퓨터공학과','Backend Developer','Python, FastAPI, REST API, SQL, Docker','상','중','기업업무 / ERP','금융 / FinTech','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(2,'2675','이서연','baseline02@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','소프트웨어공학과','LLM Application Engineer','Python, LLM, RAG, FastAPI, Docker, Documentation','상','상','기업업무 / ERP','금융 / FinTech','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(3,'3194','박지훈','baseline03@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','산업공학과','Data Engineer','Python, SQL, ETL, Airflow, Data Pipeline, Database','중','중','물류 / 커머스','제조 / 스마트팩토리','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(4,'4281','최유진','baseline04@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','기계공학과','Smart Factory Engineer','Python, SQL, MES, Manufacturing Data, Process Improvement','중','하','제조 / 스마트팩토리','물류 / 커머스','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(5,'5367','정하늘','baseline05@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','경영학과','E-commerce Service Planner','E-commerce, Service Planning, Requirements, Customer Analysis, Presentation','하','하','물류 / 커머스','금융 / FinTech','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(6,'6043','한지민','baseline06@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','시각디자인학과','UX Designer','UX, User Research, Prototyping, Service Design, Content','하','하','콘텐츠 / 미디어','교육 / EdTech','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(7,'7158','오현우','baseline07@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','정보통신공학과','Cloud Engineer','Python, AWS, Docker, Kubernetes, Linux, Deployment','상','중','개발 / DevOps','기업업무 / ERP','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(8,'8236','윤서아','baseline08@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','전자공학과','QA Automation Engineer','Python, API Testing, Automation Testing, Docker, QA','중','하','개발 / DevOps','제조 / 스마트팩토리','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(9,'9417','임도윤','baseline09@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','데이터사이언스학과','Data Scientist','Python, Machine Learning, Scikit-learn, NLP, RAG, SQL','중','상','금융 / FinTech','교육 / EdTech','2026-08-20 07:30:49');
INSERT INTO "students" VALUES(10,'5789','송예린','baseline10@test.com','$2b$12$sOwh2BqqZm..YJw8a0O4MubXFbZFtDbiiF4QfH9C4YdSQ3kJsB4MW','국어국문학과','Technical Project Manager','Project Management, Requirements, Documentation, Presentation, Stakeholder Management','하','중','교육 / EdTech','기업업무 / ERP','2026-08-20 07:30:49');
CREATE TABLE teacher_evaluations (
 student_id INTEGER PRIMARY KEY,
 python_teacher TEXT,
 ml_teacher TEXT,
 updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(student_id) REFERENCES students(id)
);
INSERT INTO "teacher_evaluations" VALUES(1,'상','중','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(2,'상','상','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(3,'중','중','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(4,'하','중','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(5,'중','하','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(7,'상','중','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(8,'중','중','2026-08-20 07:30:49');
INSERT INTO "teacher_evaluations" VALUES(9,'중','상','2026-08-20 07:30:49');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('students',10);
COMMIT;
