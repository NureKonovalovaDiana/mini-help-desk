# Mini Help Desk — V1 Traceability & Integration

Дата: 21.12.2026. Статус: DRAFT — AWAITING STUDENT APPROVAL. Крок 9 методичних вказівок.

## 1. Джерела та обсяг
Актуальні requirements.md, architecture.md v1.1, api-contract.md v1.1 (наданий api-contract (4)(1).md), a1-final-review.md v1.0 (наданий a1-final-review (2)(1).md), AI-LR1-010(2).md, попередній traceability.csv, методичні вказівки та первинний протокол V1. Повторно не виконувалися R1–R5 та A1. Наданий окремий AI-LR1-010 є остаточним джерелом для консолідації журналу; його не редаговано.

## 2. Локальні виправлення
REV-A1-01 / REV-V1-01 — CLOSED — VERIFIED: API-01/03/06/07/08 містять 500 INFRA-01 згідно з §3.3. API-01 зберігає HEALTH-01 503; чотири операції запису зберігають ERR-04; API-08 не має 409 за станом. V1-C27 PASS.
FIX-V1-01 — VERIFIED: T-NFR-02 вже містить 100% негативних сценаріїв, причину або порушене правило, відповідне поле для польових помилок, відсутність traceback.
FIX-V1-02 — VERIFIED: T-EXT-02 вже містить NaN/Infinity/-Infinity та 422 ERR-01 до пошуку, без змін.
У CSV змінено лише design_reference: актуальні версії API та architecture. Решта 16 стовпців і всі 62 Test ID незмінні. CSV UTF-8 BOM, 17 стовпців, 62 рядки даних, DRAFT, усі NOT RUN.

## 3. Покриття
44 CURRENT (7 US, 44 AC), 5 NFR, 11 SUPPLEMENTAL, 2 FUTURE — LR4. FR-01–07: 7/7 × 100% = 100% за кроком 9. FR-08 виключено. Усі 46 AC зі специфікації присутні; 9/9 маршрутів. Це документальна метрика, не покриття коду.

## 4. Локальна регресія
| ID | Перевірка | Результат |
|---|---|---|
| V1-LR01 | П'ять переліків INFRA-01, усі дев'ять маршрутів мають INFRA-01 | PASS |
| V1-LR02 | Межі HEALTH-01/ERR-04/INFRA-01 та відсутність 409 за станом API-08 | PASS |
| V1-LR03 | FIX-V1-01, усі три складові NFR-02 | PASS |
| V1-LR04 | FIX-V1-02, три літерали та 422 ERR-01 | PASS |
| V1-LR05 | CSV 62×17, повторне зчитування, 62 унікальні Test ID | PASS |
| V1-LR06 | 44 поточні та 2 майбутні AC збігаються за ID зі специфікацією; 7 US, 5 NFR, 11 T-EXT | PASS |
| V1-LR07 | API ID та route відповідають дев'яти заголовкам v1.1; версійні посилання актуалізовано | PASS |
| V1-LR08 | 7/7 FR; усі передумови, дії, результати заповнено; DRAFT/NOT RUN | PASS |
| V1-LR09 | 32 JSON-блоки v1.1 синтаксично коректні | PASS |
| V1-LR10 | Решта 16 стовпців CSV незмінні; SHA-256 усіх наявних захищених файлів незмінні | PASS |
| V1-LR11 | A1 19/0/4, I23 NOT VERIFIED, остаточний AI-LR1-010 звірено | PASS |

11 PASS / 0 FAIL / 0 NOT VERIFIED у межах локальної документальної перевірки. Не програмні тести.

## 5. Інтегрований протокол V1
Історичний результат: 40 PASS / 1 FAIL / 8 NOT VERIFIED (49 критеріїв). Чинний: 41 PASS / 0 FAIL / 8 NOT VERIFIED. Лише V1-C27 перекласифіковано; попередні PASS перенесено, а не повторно виконано.
| Критерії | Чинний статус |
|---|---|
| V1-C01–C12: повнота та простежуваність | PASS |
| V1-C13–C26: бізнес-правила та API | PASS |
| V1-C27: локальні переліки помилок | PASS — повторно перевірено |
| V1-C28: 32 JSON-приклади | PASS |
| V1-C29–C38: архітектура, діаграми, ADR | PASS |
| V1-C39–C41: статуси, погодження, обмеження | PASS |
| V1-C42: незалежний початковий аналіз до AI | NOT VERIFIED |
| V1-C43: незалежне перехресне рев'ю | NOT VERIFIED |
| V1-C44: фактичні матеріали ЛР2 | NOT VERIFIED |
| V1-C45: реалізація | NOT VERIFIED |
| V1-C46: виконання тестів | NOT VERIFIED |
| V1-C47: числові пороги NFR | NOT VERIFIED |
| V1-C48: Git commits та внесок | NOT VERIFIED |
| V1-C49: ручна перевірка V1 | NOT VERIFIED |

## 6. Чинний реєстр
D-01–16, BR-01–12 APPROVED; AD-01–06, APD-01–07, ADR-001/002 APPROVED BY STUDENT. Q-01–09, Q-R3-01, Q-R3-04, CF-01–04 RESOLVED; Q-10, Q-R3-02, Q-R4-01, FIX-A1.1-01 CLOSED — APPROVED BY STUDENT; Q-R3-03 DEFERRED — LR4; Q-COMPAT-01 OPEN / NOT VERIFIED. REV-01/02 CLOSED — VERIFIED; REV-A1-01 / REV-V1-01 CLOSED — VERIFIED. FIX-V1-01/02 VERIFIED.
R1 COMPLETED WITH LIMITATIONS; R2–R4 COMPLETED — APPROVED; R5 COMPLETED WITH LIMITATIONS — APPROVED BY STUDENT; Control A APPROVED BY STUDENT WITH LIMITATIONS. requirements APPROVED FOR DESIGN WITH LIMITATIONS. A1.1–A1.3 COMPLETED — APPROVED BY STUDENT; A1 Final Review COMPLETED — APPROVED BY STUDENT — READY FOR HANDOFF (із збереженими обмеженнями). architecture v1.1, API v1.1, діаграми погоджені; a1-final-review v1.0 чинний. AI-LR1-010 COMPLETED. V1 DRAFT — AWAITING STUDENT APPROVAL; AI-LR1-011 AWAITING STUDENT APPROVAL; traceability.csv DRAFT; Control B та F1 NOT STARTED. Історичні статуси джерел не переписано.

## 7. Ручна перевірка — PENDING
- [ ] V1-M01: 17 стовпців, 62 рядки, UTF-8, DRAFT.
- [ ] V1-M02: FR-01–07 мають US, AC, тест.
- [ ] V1-M03: 7 US, 44 AC відповідають requirements.
- [ ] V1-M04: C1–C3, AD, D, BR відповідають architecture v1.1.
- [ ] V1-M05: API-01–09, маршрути та HTTP відповідають API v1.1.
- [ ] V1-M06: 62 унікальні Test ID, передумови, дії, результати, NOT RUN.
- [ ] V1-M07: статуси, CLOSED, PATCH, AND, assignment, comments, UTC, атомарність.
- [ ] V1-M08: T-EXT-01–11; FIX-V1-02 три літерали, 422 ERR-01.
- [ ] V1-M09: FR-08/US-08/2 AC FUTURE — LR4, виключені з метрики.
- [ ] V1-M10: 5 NFR, FIX-V1-01 причина/поле/без traceback.
- [ ] V1-M11: 7/7 × 100% = 100%.
- [ ] V1-M12: 41/0/8 та локальна регресія 11/0/0.
- [ ] V1-M13: п'ять переліків INFRA-01, REV закрито, V1-C27 PASS.
- [ ] V1-M14: чинні/історичні статуси та всі обмеження.
- [ ] V1-M15: AI-LR1-011, остаточний AI-LR1-010 та погодження V1.

## 8. AI-LR1-011 — актуалізований запис
ЛР1 | 21.12.2026 | напрям учасника 1 — вимоги та інтеграція | OpenAI ChatGPT Web, GPT-6.2 | режим окремо не підтверджено.
Мета: крок 9, наскрізна простежуваність, майбутні тести, метрика та інтеграція. Вхід: джерела §1, первинний протокол V1 та погодження A1. Ключовий запит: FR→US→AC→компонент→API→майбутній тест, 44 поточні AC, 5 NFR, 11 додаткових сценаріїв, 2 майбутні AC; перевірити REV, FIX-V1-01/02, версії, покриття та статуси без зміни бізнес-правил. Первинний результат: 62 рядки, 100%, 40/1/8. Повторний: REV CLOSED, FIX-V1-01/02 VERIFIED (вже наявні), 41/0/8, локальна регресія 11/0/0, 100%, усі NOT RUN. Прийняте: погодження A1 та виправлення REV підтверджено студенткою; остаточне погодження V1 очікується. Відхилене: не зафіксовано. Перевірка: пряме читання джерел, CSV parse/roundtrip, множини ID, маршрути, JSON parse, порівняння стовпців та SHA-256 захищених файлів. Артефакти: docs/traceability.csv, v1-integration-review.md (робочий протокол). Git commit NOT VERIFIED. Ручна перевірка PENDING. Статус DRAFT — AWAITING STUDENT APPROVAL.