# Baseline Dataset v1.0

> 공통 학생 PIN: `123456`

| 익명번호 | 이름 | 이메일 | 학과 | 이전 직무 | 경력 키워드 | Python | ML/DL | 관심 1순위 | 관심 2순위 | 교사 Python | 교사 ML/DL | 선호 익명번호 |
|---:|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1842 | 김민준 | baseline01@test.com | 컴퓨터공학과 | Backend Developer | Python, FastAPI, REST API, SQL, Docker | 상 | 중 | 기업업무 / ERP | 금융 / FinTech | 상 | 중 | 2675 |
| 2675 | 이서연 | baseline02@test.com | 소프트웨어공학과 | LLM Application Engineer | Python, LLM, RAG, FastAPI, Docker, Documentation | 상 | 상 | 기업업무 / ERP | 금융 / FinTech | 상 | 상 | 1842 |
| 3194 | 박지훈 | baseline03@test.com | 산업공학과 | Data Engineer | Python, SQL, ETL, Airflow, Data Pipeline, Database | 중 | 중 | 물류 / 커머스 | 제조 / 스마트팩토리 | 중 | 중 | 4281 |
| 4281 | 최유진 | baseline04@test.com | 기계공학과 | Smart Factory Engineer | Python, SQL, MES, Manufacturing Data, Process Improvement | 중 | 하 | 제조 / 스마트팩토리 | 물류 / 커머스 | 하 | 중 | 3194 |
| 5367 | 정하늘 | baseline05@test.com | 경영학과 | E-commerce Service Planner | E-commerce, Service Planning, Requirements, Customer Analysis, Presentation | 하 | 하 | 물류 / 커머스 | 금융 / FinTech | 중 | 하 | 6043 |
| 6043 | 한지민 | baseline06@test.com | 시각디자인학과 | UX Designer | UX, User Research, Prototyping, Service Design, Content | 하 | 하 | 콘텐츠 / 미디어 | 교육 / EdTech | NULL | NULL | 9417 |
| 7158 | 오현우 | baseline07@test.com | 정보통신공학과 | Cloud Engineer | Python, AWS, Docker, Kubernetes, Linux, Deployment | 상 | 중 | 개발 / DevOps | 기업업무 / ERP | 상 | 중 | 8236 |
| 8236 | 윤서아 | baseline08@test.com | 전자공학과 | QA Automation Engineer | Python, API Testing, Automation Testing, Docker, QA | 중 | 하 | 개발 / DevOps | 제조 / 스마트팩토리 | 중 | 중 | 2675 |
| 9417 | 임도윤 | baseline09@test.com | 데이터사이언스학과 | Data Scientist | Python, Machine Learning, Scikit-learn, NLP, RAG, SQL | 중 | 상 | 금융 / FinTech | 교육 / EdTech | 중 | 상 | 5789 |
| 5789 | 송예린 | baseline10@test.com | 국어국문학과 | Technical Project Manager | Project Management, Requirements, Documentation, Presentation, Stakeholder Management | 하 | 중 | 교육 / EdTech | 기업업무 / ERP | NULL | NULL | NULL |

## 설계 검증
- 학생 수: 10명
- Python 자기평가: 상 3 / 중 4 / 하 3
- ML/DL 자기평가: 상 2 / 중 4 / 하 4
- 교사평가: 8명 평가 / 2명 미평가(6043, 5789) → fallback 검증
- 자기평가와 교사평가 불일치 사례 포함: 4281, 5367, 8236
- 상호선택: 1842↔2675, 3194↔4281
- 단방향선택: 5367→6043, 6043→9417, 7158→8236, 8236→2675, 9417→5789
- 선호 없음: 5789 (preferences 행은 존재하고 preferred_student_id는 NULL)
- 직무/학과/도메인/경력키워드가 한 종류에 과도하게 몰리지 않도록 분산
- 새 컬럼 없음: v1.0 스키마만 사용
- 익명번호 및 학생 입력 순서 고정: Baseline 재현성 확보

## 파일 적용 주의
- 이 DB는 Baseline 전용이므로 기존 `team_matching.db`를 덮어쓰기 전에 원본을 백업할 것.
- 앱에서 사용하는 도메인 문자열과 동일한 형태로 구성함.
- `.sql` 파일은 동일 DB를 재생성할 수 있는 전체 SQLite dump임.
