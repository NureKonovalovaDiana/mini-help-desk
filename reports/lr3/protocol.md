# LR3 --- Mini Help Desk: Testing, Debugging & Security

**Accumulated protocol --- v1.5**\
**Дата:** 23.12.2026\
**Дисципліна:** Штучний інтелект у програмній інженерії\
**Поточний стан:** P6 COMPLETED --- APPROVED WITH LIMITATIONS; Control F PASSED. P7 blocks A/B APPROVED; P7.5 COMPLETED --- VERIFIED; Control G PENDING; release NOT EXECUTED.

## 1. Призначення та джерела

Протокол консолідує погоджені рішення, перевірки, докази та обмеження ЛР3. Проєкт Mini Help Desk: Python, FastAPI, Pydantic, SQLite, Pytest, Git. AI: GPT-6.2, ChatGPT Web, Chat-only; thinking effort NOT VERIFIED. Агентні задачі не використовувалися. Протокол не замінює первинні логи, AI-журнал або звіт lab-03.md.

Джерела: методичні вказівки LR3_Mini_Issue_Tracker_Testing_Debugging_Security, архів mini-help-desk, погоджені записи чату, файли P1--P2, p3-evidence.zip, p4-evidence.zip. Виконання локальних команд здійснював студент; AI аналізував надані докази. Це консолідована реконструкція журналу, а не дослівний експорт усіх повідомлень.

## 2. P0 --- Planning & Baseline Decisions

**Status: COMPLETED --- APPROVED WITH LIMITATIONS.**

  -------------------------------------------------------------------------------------------------------------------------------------------------------------
  ID                                  Погоджене рішення
  ----------------------------------- -------------------------------------------------------------------------------------------------------------------------
  LR3-D01                             Варіант B: CONTRACT-LR2 --- експериментальний oracle; SPEC-LR1 --- нормативна специфікація. Розбіжності не приховувати.

  LR3-D02                             Окремі Git worktrees для baseline, мутацій та виправлень.

  LR3-D03                             Фактичне індивідуальне виконання; не вигадувати другого учасника.

  LR3-D04                             Три незалежні мутації M1--M3.

  LR3-D05                             Chat-only, ручне застосування та перевірка студентом.

  LR3-D06                             tracker-slice v1, Slice B для M1; Skill незмінний.

  LR3-D07                             План P1--P7 із контрольними точками A--G.

  LR3-D08                             Консолідований review P1, мінімум проміжної документації.
  -------------------------------------------------------------------------------------------------------------------------------------------------------------

### ISS-LR3-001 --- Contract Baseline Mismatch

  ------------------------------------------------------------------------------------------------------------------------------------
  Аспект                  SPEC-LR1 (docs/lab01)                        CONTRACT-LR2 (docs/)
  ----------------------- -------------------------------------------- ---------------------------------------------------------------
  AC                      44 поточні                                   20 поточних

  requester_id/category   Зарезервовані nullable, недоступні клієнту   requester_id обов'язковий; category enum, default other

  Призначення             Agent A/B                                    Test User 1, Support Specialist 2; лише specialist assignable

  OPEN → CLOSED           Дозволено                                    Заборонено

  PATCH закритої заявки   Заборонено                                   Немає такої перевірки

  No-op PATCH             updated_at незмінний                         updated_at оновлюється

  Description             Без trim                                     str_strip_whitespace=True

  Сортування              created_at ASC, id ASC                       id ASC

  US04/US05/US07          Status / assignment / persistence            Assignment / status / filters
  ------------------------------------------------------------------------------------------------------------------------------------

Погодження викладачем варіанта B та індивідуального виконання не підтверджено. FR-08/US-08 --- FUTURE LR4. Не стверджувати повне покриття 44 AC SPEC-LR1.

### Git baseline

  -----------------------------------------------------------------------------------
  Об'єкт                                   Ідентифікатор
  ---------------------------------------- ------------------------------------------
  main / integration start                 e076c9771129276b1e20ee1861b18512312f987d

  lab02-implemented annotated tag object   60998c9fcbcee19f2bf4ec34c8c0a83144ff4069

  R0 / T0 peeled commit                    a7f742949b5ad78bf3971cd5862791fbc8251f45

  R0 app tree                              818634c507894710cf524251b85b4e95b043de3f

  T0 tests tree                            2842f062c3fd5555a4fed4812dac7a901df15baa

  Skill tree                               02982a5721a689e4ebc72968a99b34b0bca7c030

  Lock blob                                5dd1eef4be1a0d6adc5c7627df12447b5233b86c
  -----------------------------------------------------------------------------------

Між тегом LR2 та main додано документацію LR1; app/tests/.agents не змінено. lr3/integration створено від main, lr3/baseline від R0. Один interpreter з .venv основного репозиторію. Не виконувати глобальний git clean, не змінювати залежності, не переносити штучні дефекти у фінальну інтеграцію.

## 3. P1 --- Baseline Verification

**Status: COMPLETED WITH LIMITATIONS --- STUDENT APPROVED. Control A: PASSED.**

### P1.1--P1.3 --- Preparation, environment and integrity

22.12.2026, p1-preparation.txt: baseline a7f7429, integration e076c97; контрольовані Git diff exit 0, початкові сторонні файли відсутні. Python 3.11.1; SQLite 3.39.4; FastAPI 0.168.3; Pydantic 2.14.4; HTTPX 0.29.0; Starlette 1.11.2; Pytest 9.2.0; pytest-cov 7.1.0; Coverage 7.18.0; Ruff 0.17.8; Bandit 1.9.4. pip check: No broken requirements found. Додатковий colorama==0.4.6 поза lock; не видалявся. Python відрізняється від LR2. Кирилиця у частині логів відображається некоректно.

### P1.4--P1.6 --- T0, coverage, Bandit

-   T0 collection: 21, exit 0; run: 21 PASS, 1 warning, 2.66 s, exit 0.
-   Coverage run: 21 PASS, 1 warning, 3.70 s, exit 0. Line 230/238 = 96.64%; branch 29/32 = 90.62%; combined 95.93%. 8 missing lines, 3 missing branches, 3 partial branches.
-   Bandit R0: `python -m bandit -r app -f json -o reports/lr3/bandit-r0.json`; 566 LOC, 0 findings, 0 errors, 0 nosec, 0 skipped tests, exit 0. Не є доказом відсутності вразливостей.
-   StarletteDeprecationWarning щодо HTTPX/TestClient --- відоме неблокуюче обмеження. PowerShell NativeCommandError на stderr Bandit INFO не означав невдалий запуск. JSON coverage прочитано Python після проблеми ConvertFrom-Json з порожніми ключами.

  Модуль          T0 lines Прогалини
  ------------- ---------- --------------------------------------------
  database.py        22/22 ---
  main.py            16/17 26 health
  routes.py          48/52 43--44, 108, 139
  schemas.py         56/56 6/6 branches
  services.py        88/91 48, 123, 181; arcs 47→48, 122→123, 180→181

### P1.7--P1.8 --- Gap analysis and Control A

20 AC CONTRACT-LR2: 14 FULL, 6 PARTIAL, 0 ABSENT. Часткові: AC-01-01 (unique ID), AC-01-03 (інші invalid create), AC-03-01 (незмінність непереданих полів), AC-03-02 (mixed business-invalid PATCH), AC-05-02 (заборонені переходи), AC-05-03 (same-status). T0 охоплює 4/9 пар статусів. Відсутні OPEN→OPEN, OPEN→CLOSED, IN_PROGRESS→OPEN, IN_PROGRESS→IN_PROGRESS, CLOSED→IN_PROGRESS.

Gap register: G01 health; G02 unknown requester route; G03 missing PATCH route; G04 missing status route; G05 unknown requester service; G06 missing PATCH service; G07 missing status service; G08 mixed PATCH; G09 apostrophe; G10 forbidden transitions; G11 same-status; G12 unique IDs; G13 unchanged fields; G14 validation boundaries; G15 full state after bad assignment; G16 independent ticket/timestamps; G17 comment boundaries; G18 ordering; G19 technical leakage. G01/G12/G14/G16--19 MEDIUM, інші HIGH. Гіпотеза до експерименту: T0 виявить M1, не виявить M2/M3; не вважати вимірюванням.

## 4. P2 --- Test Generation, Review & Freeze

**Status: COMPLETED WITH LIMITATIONS --- STUDENT APPROVED. Control B: PASSED.**

### P2.1--P2.3 --- AI package and review

Один початковий AI-пакет: 8 тестових випадків, лише додавання тестів, без mocks, прямого доступу до БД, змін R0/T0/Skill/deps. Перша відповідь збережена в t-ai-draft.txt, але експорт не містив повного коду. Оригінальний блок коду додатково надано як t-ai-code-raw.py без повторної генерації за повідомленням студента. AST: 8 функцій тестів, 4 helpers, без параметризації, синтаксис коректний. Точну відповідність відновленого коду першій відповіді незалежно не доведено.

  ---------------------------------------------------------------------------------------------------------------------------
  ID                      Сценарій                                                              Рішення
  ----------------------- --------------------------------------------------------------------- -----------------------------
  AI-T01                  Mixed PATCH priority high + assignee 999, 422, full GET unchanged     ACCEPTED

  AI-T02                  Unique IDs, Save button та O'Brien, точний POST/GET                   ACCEPTED

  AI-T03                  OPEN→CLOSED, 409, unchanged                                           ACCEPTED; конфлікт SPEC-LR1

  AI-T04                  IN_PROGRESS→OPEN, 409, unchanged                                      ACCEPTED

  AI-T05                  CLOSED→IN_PROGRESS, 409, unchanged                                    ACCEPTED

  AI-T06                  OPEN→OPEN, 200, unchanged                                             ACCEPTED

  AI-T07                  IN_PROGRESS→IN_PROGRESS, 200, unchanged                               ACCEPTED

  AI-T08                  Multi-field PATCH title/priority, інші поля незмінні, UTC timestamp   ACCEPTED WITH LIMITATION
  ---------------------------------------------------------------------------------------------------------------------------

7 ACCEPTED, 1 ACCEPTED WITH LIMITATION, 0 revised/rejected. AI-T08 не доводить незалежно факт оновлення updated_at; строгий часовий assert не додано. REV-P2-01 CLOSED CODE RECOVERED; REV-P2-02 OPEN KNOWN LIMITATION; REV-P2-03 STATICALLY VERIFIED; REV-P2-04 runtime verified у P2.6.

### P2.4 --- Student scenarios

  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  ID               Сценарій                                                                                                                      Cases Origin
  ---------------- ------------------------------------------------------------------------------------------------------------- --------------------- --------------------------------------------
  ST-T01           Unknown requester, 422, list unchanged                                                                                            1 STUDENT-AUTHORED з методичною AI-допомогою

  ST-T02           Missing title / requester_id                                                                                                      2 AI-ASSISTED-IMPLEMENTATION

  ST-T03           Invalid description/category/priority, unknown field, forbidden id/status/assignee_id/created_at/updated_at                       9 AI-ASSISTED-IMPLEMENTATION

  ST-T04           PATCH missing ticket / status, 404, list unchanged                                                                                2 AI-ASSISTED-IMPLEMENTATION
  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Статичний review: 12 PASS, 0 FAIL, 2 NOT VERIFIED до runtime. Студент підтвердив py_compile/Ruff. 14 додаткових випадків; 13 AI-assisted не видавати за самостійні. Початковий пакет AI обмежено 8, але додаткова AI-assisted реалізація потребує прозорого академічного розкриття; повна відповідність ліміту методички не стверджується.

### P2.5--P2.7 --- Integration, execution, coverage

T1 candidate: 21 INHERITED-T0 + 8 AI-ACCEPTED + 1 STUDENT-AUTHORED + 13 AI-ASSISTED-IMPLEMENTATION = 43. Collection 43 (0.28 s); run 43 PASS, 1 warning, 7.61 s, exit 0. R0 не змінено; реальних дефектів baseline цими тестами не виявлено.

  Метрика                    T0        T1            Δ
  ------------------- --------- --------- ------------
  Cases                      21        43          +22
  Lines                 230/238   237/238           +7
  Line coverage          96.64%    99.58%   +2.94 п.п.
  Branches                29/32     32/32           +3
  Branch coverage        90.62%      100%   +9.38 п.п.
  Combined coverage      95.93%    99.63%   +3.70 п.п.

Єдина непокрита лінія main.py:26 (health). Routes 52/52, services 91/91, schemas 56/56, database 22/22. G01 deferred; G02--07 closed; G08--13 selected cases closed; G14 partial; G15 selected case verified; G16 partial; G17--18 deferred; G19 P6.

### AC traceability (CONTRACT-LR2)

  AC         Tests
  ---------- ------------------------------------
  AC-01-01   T01, AI-T02
  AC-01-02   T01
  AC-01-03   T02, ST-T01--03
  AC-02-01   T03
  AC-02-02   T03, T13, AI-T02
  AC-02-03   T03
  AC-03-01   T07, AI-T08 (timestamp limitation)
  AC-03-02   T07, T14, AI-T01
  AC-04-01   T08
  AC-04-02   T08
  AC-04-03   T08, AI-T01
  AC-05-01   T09
  AC-05-02   T10, AI-T03--05
  AC-05-03   T09, AI-T06--07
  AC-06-01   T11, T13
  AC-06-02   T11
  AC-06-03   T12
  AC-07-01   T04, T06
  AC-07-02   T05, T06
  AC-07-03   T06

20/20 core AC covered, із зазначеним обмеженням updated_at. 9/9 пар статусів. Це не повна перевірка SPEC-LR1. NFR: локальний запуск, persistence, tmp_path та Git підтверджено в межах сценаріїв; security і документація не повністю перевірені.

### P2.8 --- Freeze

T1 FROZEN: `869ae6f412c0b29cc3cd4306a610d5b78bf45d81`; tests tree `a6f6caaf37e6c74ed2918c440e8aaaa251a7f4ad`. Direct parent R0. Додано лише tests/test_lr3_contract.py та tests/test_lr3_student.py. Freeze 22.12.2026 21:58:34. Control B 12/12 PASS.

REV-P2-05: Git SHA256 відрізнялися через CRLF→LF (core.autocrlf=true, i/lf w/crlf). Original == Working; Equal after EOL normalization=True для обох файлів. CLOSED VERIFIED; не потрібно amend або повторний run.

  -------------------------------------------------------------------------------------------------------------------------------------------------------------
  File                    SHA256 original                                                    SHA256 Git LF
  ----------------------- ------------------------------------------------------------------ ------------------------------------------------------------------
  AI                      2f4e6b6a6fa5743e40a4f6bfce756ac7cc1f17aa8b57ccf1969765f5e51e1729   fa3ab009a5eb24c1d3935cf673fef96a28626150d4da660f1c0e9fcde6f0ece9

  Student                 97de9d5ab94575e71cd169ccd853430bb793c713897beac8a9df9a26664faa6d   1020208def9eb79fbc4cf1c77b4f1499bb438eab6b8e3c2793b4f8b5bcf1def0
  -------------------------------------------------------------------------------------------------------------------------------------------------------------

## 5. P3 --- Independent Mutation Preparation

**Status: COMPLETED --- APPROVED. Control C: PASSED (12 PASS, 0 FAIL, 1 NOT INDEPENDENTLY VERIFIED).**

  -------------------------------------------------------------------------------------------------------------------------------------
  Mutation                Commit                                     Minimal change
  ----------------------- ------------------------------------------ ------------------------------------------------------------------
  M1                      9b02006e0b8867a7b36cce1a5616faaf86eddfaf   CLOSED set includes OPEN; +1/-1

  M2                      c40f48f1f9f149b60a923e2fdbb74512408ffc2b   Early priority UPDATE + commit before assignee validation; +11/0

  M3                      2424a02844af5b779ae0766029763b9e420f59a5   title interpolated into INSERT instead of bound parameter; +2/-3
  -------------------------------------------------------------------------------------------------------------------------------------

Усі три прямі нащадки R0, лише app/services.py змінено; T0 tree, Skill, lock незмінні. Worktrees чисті. M3 спочатку не був закомічений (REV-P3-01), потім підтверджено правильний коміт; CLOSED VERIFIED.

Контрольний AI-generated mutation_control.py поза tests/, окремі TemporaryDirectory DB, health 200, правильний import, raise_server_exceptions=False. Шість контрольних запусків PASS, exit 0; це не Pytest mutation runs.

  ----------------------------------------------------------------------------------------------------------------
  Control                 R0                                        Mutated
  ----------------------- ----------------------------------------- ----------------------------------------------
  M1                      409, CLOSED, full state unchanged         200, OPEN

  M2                      422, medium/2, full state unchanged       422, high/2, updated_at unchanged

  M3                      Save button та O'Brien 201, exact title   Save button 201, O'Brien 500, list unchanged
  ----------------------------------------------------------------------------------------------------------------

M3 підтверджує дефект обробки даних, а не успішну SQL-ін'єкцію. Відсутність попередніх P4 прогонів незалежно не перевірено. Гіпотези T0 1/3, T1 3/3; на P3 score NOT MEASURED.

## 6. P4 --- Mutation Experiment

**Status: COMPLETED --- APPROVED. Control D: PASSED (12 PASS, 0 FAIL, 1 NOT INDEPENDENTLY VERIFIED).**

Точні frozen snapshots T0/T1 тимчасово відтворено через git restore --staged --worktree. Перед кожним прогоном перевірено commit, tests tree, node IDs, import, сторонні файли. Після прогону відновлено T0; нових комітів не створено. JUnit XML і raw CSV збережено.

REV-P4-01: початкова перевірка текстових шляхів Python/PowerShell FAIL до collection. Замінено на Path.samefile(); RUN-01 успішний, CLOSED VERIFIED. Точна першопричина відмінності шляхів не встановлена; кирилиця в логах спотворена. Перший невдалий preflight не є експериментальним прогоном.

  -----------------------------------------------------------------------------------------------------------------------------------------------------------
  Run      Mutation   Suite     Executed    Passed    Failed      Exit Detection      Test
  -------- ---------- ------- ---------- --------- --------- --------- -------------- -----------------------------------------------------------------------
  RUN-01   M1         T0              21        20         1         1 DETECTED       tests.test_tickets::test_t10_forbidden_status_transition

  RUN-02   M1         T1              43        42         1         1 DETECTED       tests.test_tickets::test_t10_forbidden_status_transition

  RUN-03   M2         T0              21        21         0         0 NOT DETECTED   ---

  RUN-04   M2         T1              43        42         1         1 DETECTED       tests.test_lr3_contract::test_ai_t01_patch_atomicity_invalid_assignee

  RUN-05   M3         T0              21        21         0         0 NOT DETECTED   ---

  RUN-06   M3         T1              43        42         1         1 DETECTED       tests.test_lr3_contract::test_ai_t02_unique_ids_and_exact_titles
  -----------------------------------------------------------------------------------------------------------------------------------------------------------

192 executions, 188 passed, 4 failed, 0 errors, 0 skipped. Усі 6 прогонів валідні; 6/6 гіпотез підтверджено. M1 T10: 200 замість 409 (tests/test_tickets.py:198). M2 AI-T01: after != before, priority high замість medium (tests/test_lr3_contract.py:123). M3 AI-T02: sqlite3.OperationalError near "Brien": syntax error (app/services.py:52); TestClient передає виняток тесту, на відміну від HTTP 500 у P3.

  Metric                   T0     T1   Improvement
  ------------------ -------- ------ -------------
  Detected / valid        1/3    3/3            +2
  Mutation Score       33.33%   100%   +66.67 п.п.

MS = detected / valid × 100%. Високе line coverage T0 не гарантувало виявлення M2/M3. 100% score обмежено трьома обраними мутаціями. Повний повторний аудит залежностей не проводився. Відсутність початих виправлень незалежно не перевірено. Студент погодив матрицю та Control D. Raw CSV залишити незмінним; фінальна mutation-matrix.csv підготовлена в чаті, фізичне збереження не перевірено.

## 7. P5 --- Debugging & Fixes

### P5.1 --- Student Hypotheses

**Status: COMPLETED --- APPROVED. Origin: STUDENT-AUTHORED.** Оригінальні формулювання до нової AI-пропозиції патча збережено дослівно.

#### M1 --- Forbidden Status Transition

Припускаю, що причиною дефекту є відсутня або некоректна перевірка допустимості переходу між статусами в сервісному шарі. Через це система дозволяє повторно відкрити закриту заявку, порушуючи AC-05-02. Для усунення дефекту необхідно перевіряти допустимість переходу перед оновленням запису. Після виправлення запит має повертати HTTP 409, а статус заявки повинен залишатися CLOSED.

#### M2 --- Partial PATCH Persistence

Припускаю, що причиною дефекту є збереження валідного поля priority до завершення перевірки всіх переданих даних. Після виявлення некоректного assignee_id система повертає HTTP 422, але попередня зміна вже збережена. Для забезпечення атомарності необхідно виконувати повну валідацію перед записом та використовувати єдину транзакцію з можливістю rollback у разі помилки. Після відхилення запиту всі поля заявки повинні залишатися незмінними.

#### M3 --- Unsafe SQL Interpolation

Припускаю, що причиною дефекту є безпосереднє підставляння назви заявки в текст SQL-запиту. Апостроф у назві O'Brien порушує синтаксис запиту, оскільки інтерпретується як службовий символ SQL. Для усунення дефекту необхідно використовувати параметризовані SQL-запити, передаючи значення окремо від тексту запиту. Після виправлення заявка повинна успішно створюватися, а її назва --- зберігатися без змін.

AI review: 15 PASS, 0 FAIL (симптом, контракт, причина, напрям виправлення, очікувана поведінка для кожної мутації). M1 CONFIRMED AND REFINED; M2/M3 CORRECT. Студент уже знав мутації та результати P3--P4; це не blind debugging. Evidence E23, E26; M2 hypothesis для E28.

### P5.2 --- Skill-assisted M1 Diagnosis

**Status: COMPLETED --- APPROVED.** Skill tracker-slice v1, Slice B --- Editing, assignment and status transitions. Chat-only. Джерела: SKILL.md, references/slices.md, docs/requirements.md §3--4, docs/architecture.md §9, docs/api-contract.md §3, 4.6--4.7, docs/traceability.csv, app/services.py, m1.patch, P4. Traceability FR-05 → US-05 → AC-05-02 → T10. Related T07/T08/T09/T14. Existing validation is present; root cause: incorrect ALLOWED_TRANSITIONS entry for CLOSED.

Approved repair (applied during P5.3):

``` diff
-    "CLOSED": {"CLOSED", "OPEN"},
+    "CLOSED": {"CLOSED"},
```

Лише app/services.py; без зміни тестів, Skill, залежностей. Skill step 9 щодо нових/змінених тестів не застосовується через frozen T1. Human approval before implementation: APPROVED. Correction attempt limit: 2. Static review 10 PASS, 0 FAIL, 3 NOT VERIFIED (runtime, Ruff, git diff --check). Evidence E24.

### P5.3 --- M1 Fix & Verification

**Status: COMPLETED --- APPROVED.** Date: 22.12.2026, final log 23:13:36. Student approved P5.1/P5.2 and the patch before implementation. Student executed the AI-assisted PowerShell procedure locally.

| Run | Passed | Failed | Errors | Skipped | Exit | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| T10 before | 0 | 1 | 0 | 0 | 1 | 0.48 |
| T10 after | 1 | 0 | 0 | 0 | 0 | 0.40 |
| T1 regression 01 | 43 | 0 | 0 | 0 | 0 | 5.74 |
| T1 regression 02 | 43 | 0 | 0 | 0 | 0 | 5.92 |

FAIL: T10 line 198, assert 200 == 409. FIX: only CLOSED transition set changed, removing OPEN. PASS: same T10. Both regression XML sets exactly match collection and P4 frozen T1 reference (43 unique node IDs). Total 88 executions, 87 passed, 1 intended failure. Ruff exit 0. Known Starlette warning in each run.

- Branch: `lr3/m1-fixed`; commit `97ee6f405cf75a4b438b37fa9806a45442504f21`; parent `9b02006e0b8867a7b36cce1a5616faaf86eddfaf`.
- Only app/services.py changed relative to M1; final tracked tree matches R0 according to final log. T0 restored before commit; T1 tree unchanged. Skill tree and lock blob match P1. All six protected refs unchanged; repair worktree clean.
- E25-A before log/XML; E25-B patch; E25-C after log/XML; E25-D/E regression logs/XML; E25-F Ruff; E25-G final verification; E25-H collection; E25-I archive. All reviewed.
- Limitations: local commands not independently rerun; standalone git diff --check exit codes and intermediate no-extra-files/import assertions not saved in archive. Successful workflow and final tracked-tree evidence support completion; those intermediate checks were subsequently confirmed by the student; 15 PASS, 0 FAIL (mixed evidence). No dependency audit repeated. Mutation Score unchanged.

### P5.4 --- M2 Atomicity Analysis

**COMPLETED --- REVIEWED; student approval pending.** E14/E19/E28. The early priority UPDATE and COMMIT precede assignee validation. R0 returns 422 with full state unchanged; M2 returns 422 but priority changes medium to high, assignee remains 2 and updated_at unchanged. Validate all fields before writing, use one transaction, commit only on success, rollback uncommitted changes on failure. Rollback cannot undo an earlier commit. Student hypothesis confirmed. No M2 repair commit required or created. No new runtime execution.

### P5.5 --- M3 Debugging & Fix

**COMPLETED --- VERIFIED; student approval pending.** Final log 22.12.2026 23:38:33. Student applied the proposed restoration of parameterized INSERT from R0 in a separate worktree.

| Run | Passed | Failed | Errors | Skipped | Exit | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| AI-T02 before | 0 | 1 | 0 | 0 | 1 | 1.14 |
| AI-T02 after | 1 | 0 | 0 | 0 | 0 | 0.36 |
| T1 regression 01 | 43 | 0 | 0 | 0 | 0 | 6.72 |
| T1 regression 02 | 43 | 0 | 0 | 0 | 0 | 5.93 |

FAIL: sqlite3.OperationalError near Brien, services.py:52. FIX: remove f-string, restore nine placeholders and payload.title parameter (+3/-2 lines). PASS: same AI-T02. Both XML node sets and collection match 43 frozen T1 nodes exactly. Ruff exit 0; working, staged and final staged diff checks exit 0. Known Starlette warning in each run. No proof of universal SQL injection resistance.

- Branch `lr3/m3-fixed`; commit `0f6a8c2161d9ac632e1762ffd210478733735f49`; parent `2424a02844af5b779ae0766029763b9e420f59a5`.
- Final report: only app/services.py changed relative to M3; empty difference from R0 and clean working status. Seven protected refs unchanged. T0 tree, T1 tree, Skill tree and lock blob match references.
- E27-A before log/XML; B patch; C after log/XML; D/E regressions; F Ruff; G final verification; H collection; I archive; J git-checks.txt. All verified from supplied evidence; archive reviewed.

### P5.6 --- Consolidated Regression & Integrity

**COMPLETED --- REVIEWED.** E28-A: reuse M1/M3 final reports and regression XML; four full regressions each 43/43 PASS. Both targeted fail/fix/pass cycles verified. M1 intermediate checks student-confirmed; M3 git-checks.txt records all three exit codes and summary of frozen tests/import/controlled files. Both repairs match R0 according to reports; original mutation refs preserved. No additional runs required. No independent local execution, no fresh all-worktree filesystem audit or installed dependency audit. Mutation Score unchanged (T0 33.33%, T1 100%).

### P5.7 --- Control E

**COMPLETED --- APPROVED. Control E PASSED (13/13).** Student explicitly approved P5.4--P5.7 and protocol v1.2.

## 8. P6 --- Security Verification; P7 handoff

**P6.1--P6.2 --- COMPLETED --- APPROVED (10/10).** Student approved plan and block A. Guide steps 10--11: identical scanner version/options, commit IDs, finding explanation and decision, evidence-backed claims register; final Ruff deferred to P7.

### P6.1--P6.2 --- Static Security Analysis

Bandit 1.9.4; `python -m bandit -r app -f json -o <report>`; six Python files, no global exclusions, nosec=0, skipped_tests=0. R0 report reused, not rerun.

| Version | Commit | LOC | Findings | B608 | Errors | Exit |
|---|---|---:|---:|---:|---:|---:|
| R0 | a7f742949b5ad78bf3971cd5862791fbc8251f45 | 566 | 0 | 0 | 0 | 0 |
| M3 | 2424a02844af5b779ae0766029763b9e420f59a5 | 565 | 1 | 1 | 0 | 1 |
| M3-fixed | 0f6a8c2161d9ac632e1762ffd210478733735f49 | 566 | 0 | 0 | 0 | 0 |

B608 hardcoded_sql_expressions, app/services.py:53 (53--66), MEDIUM severity and confidence, CWE-89. Direct interpolation of title into SQL is a potential injection vector; AI-T02 with O'Brien reproduces syntax error, reverse patch restores bound parameters and target test passes. CONFIRMED / TRUE POSITIVE. Successful injection was not demonstrated. Zero findings after repair does not prove absence of vulnerabilities. Bandit exit 1 is expected for finding. R0 and M3-fixed have identical file LOC totals; only services.py differs in M3 (222 vs 223). Archive CRC valid; R0 JSON byte-identical to supplied P1 report. PRE/POST Git evidence preserves all eight protected refs, T0/T1, Skill and lock; M3-fixed matches R0. NativeCommandError nonblocking; mixed log encoding ISS-LR3-019. No fresh local execution by AI.

### P6.3 --- Manual Security Review

**COMPLETED --- APPROVED WITH LIMITATIONS.** Prior static source/AST review and existing runtime evidence accepted by student. Scope R0/CONTRACT-LR2, with M3 and M2 comparisons.

| ID | Result | Basis and limitation |
|---|---|---|
| SEC-01 | PASS | Parameterized INSERT in R0 and M3-fixed; AI-T02, E27/E29/E30. |
| SEC-02 | PASS | 19 SQL calls reviewed (16 services.py, 3 database.py); static SQL, bound values; filtering in Python. |
| SEC-03 | PASS | Pydantic extra forbid, trim, length, Literal, positive IDs, PATCH checks; T02/T07/T11/T14/ST-T01--03. No exhaustive coercion/large-ID testing. |
| SEC-04 | PASS | User/ticket existence, specialist role, transitions; T03/T08/T09/T10/T11/T12, AI-T01/T03--07, ST-T01/T04. Not authorization. |
| SEC-05 | PASS | Validation before UPDATE, transaction commit/rollback; AI-T01 and M2 E14/E19/E28. No concurrency/crash/commit-failure tests. |
| SEC-06 | PARTIAL | Controlled domain exceptions map to 404/422/409; unexpected infrastructure errors not exhaustively verified; ISS-LR3-020. |
| SEC-07 | PARTIAL | Controlled messages reviewed, T03 exact detail; no exhaustive HTTP leakage assertions. Internal pytest traceback is not client leakage evidence; ISS-LR3-021. |
| SEC-08 | PASS | Function-scope tmp_path fixture, T13 separate persistence DB, isolated worktrees. |
| SEC-09 | PASS | No explicit embedded secrets found in six app Python files; not repository/history secret scan. |
| SEC-10 | KNOWN LIMITATION | No authentication/authorization; requester_id/author_id do not establish identity; ISS-LR3-011. Local educational MVP, not public production-ready. |

Totals: 7 PASS, 2 PARTIAL, 1 KNOWN LIMITATION, 0 FAIL. E31 reviewed and approved. No new blocking R0 defect established; no implementation or frozen test changes.

### P6.4 --- Claims Verification

**COMPLETED --- APPROVED.** Student confirms saving reports/lr3/claims-register.csv. CSV checked: eight unique IDs, eight columns, all CONFIRMED. E32.

| Claim | Evidence | Status |
|---|---|---|
| CL-AI-01 Incorrect CLOSED transitions | E13/E16/E25-A | CONFIRMED |
| CL-AI-02 Reverse M1 patch restores behavior | E25-B/C | CONFIRMED |
| CL-AI-03 Premature COMMIT causes partial PATCH | E14/E19/E28 | CONFIRMED |
| CL-AI-04 Title interpolation causes apostrophe syntax error | E21/E27-A | CONFIRMED |
| CL-AI-05 SQL parameters restore tested behavior | E27-B/C | CONFIRMED |
| CL-AI-06 M1-fixed full T1 passes | E25-D/E | CONFIRMED |
| CL-AI-07 M3-fixed full T1 passes | E27-D/E | CONFIRMED |
| CL-BANDIT-01 B608 potential injection vector | E29/E30/E27 | CONFIRMED |

Precision AI=7/(7+0)=100%; Bandit=1/(1+0)=100%; both 0 REFUTED, 0 NOT VERIFIED in selected register. AI received known mutations and symptoms; selected claims are not independent and do not measure blind discovery. Bandit sample one finding; no recall or global security guarantee. Zero-finding reports not counted as TP.

### P6.5 --- Final Review & Control F

13/13 process criteria PASS on supplied evidence, prior approved review and student confirmation (not 13 security guarantees):

1. Same Bandit version/options (E06/E29/E30).
2. R0 report preserved (byte comparison).
3. M3 JSON obtained (E29).
4. M3-fixed JSON obtained (E30).
5. Findings/severity/confidence compared (E30-A).
6. B608 verified (E29/E30).
7. SQL parameterization reviewed (E31/E27).
8. Manual security review completed with limitations (E31).
9. Claims CSV prepared and student confirms local saving (E32).
10. Claims classified by evidence (E32).
11. Limitations recorded (SEC-06/07/10 and issues).
12. Protected Git artifacts preserved in block A logs (E32-A/B); no fresh local audit in block B/C.
13. Accumulated protocol v1.3 and consolidated AI activity entries prepared; final docs/ai-log.md reconciliation remains P7.

**Control F --- PASSED (13/13); P6 COMPLETED --- APPROVED WITH LIMITATIONS.** Student explicitly approved v1.3 and limitations before P7. No new pytest/Bandit runs or changes to app/tests/Skill/dependencies.

P7 Final Integration: лише T1, справжні baseline fixes (якщо будуть) і документація; не переносити штучні мутації/repair commits. Оновити docs/traceability.csv, docs/ai-log.md, docs/lab-03.md; зберегти docs/lab01. Final pytest/Ruff/Git, clean state, student approval, lab03-verified tag. Control G PENDING.

## 9. Evidence register

  ------------------------------------------------------------------------------------------------------------------
  Evidence                Content                                      Status
  ----------------------- -------------------------------------------- ---------------------------------------------
  LR3-E01                 Refs/status                                  STUDENT-CONFIRMED

  LR3-E02                 Unchanged app/tests/Skill                    VERIFIED

  LR3-E03                 Environment/pip                              VERIFIED WITH LIMITATIONS

  LR3-E04                 T0 collection/run                            VERIFIED

  LR3-E05                 T0 coverage, gaps, AC review                 VERIFIED / APPROVED

  LR3-E06                 Bandit R0                                    VERIFIED

  LR3-E07                 Raw AI draft/code/hash                       VERIFIED WITH LIMITATION

  LR3-E08                 AI test review                               STUDENT-APPROVED

  LR3-E09                 Student scenarios/origins                    APPROVED / RUNTIME VERIFIED

  LR3-E10                 T1 R0 run                                    VERIFIED

  LR3-E11                 T1 coverage/comparison                       VERIFIED

  LR3-E12                 T1 freeze/EOL verification                   VERIFIED

  LR3-E13                 M1 patch/control                             VERIFIED

  LR3-E14                 M2 patch/control                             VERIFIED

  LR3-E15                 M3 patch/control; isolation/script/archive   VERIFIED / REVIEWED

  LR3-E16                 RUN-01 M1/T0                                 VERIFIED

  LR3-E17                 RUN-02 M1/T1                                 VERIFIED

  LR3-E18                 RUN-03 M2/T0                                 VERIFIED

  LR3-E19                 RUN-04 M2/T1                                 VERIFIED

  LR3-E20                 RUN-05 M3/T0                                 VERIFIED

  LR3-E21                 RUN-06 M3/T1                                 VERIFIED

  LR3-E22                 Matrix/score; isolation/node IDs/archive     VERIFIED; final CSV save not verified

  LR3-E23                 M1 student hypothesis                        APPROVED

  LR3-E24                 Skill v1 Slice B diagnosis                   APPROVED; applied in P5.3

  LR3-E25                 M1 fail/fix/pass                             VERIFIED; intermediate checks student-confirmed

  LR3-E26                 M3 student hypothesis                        APPROVED

  LR3-E27                 M3 fail/fix/pass                             VERIFIED

  LR3-E28                 M2 analysis / final isolation                REVIEWED; E28-A integrity reviewed

  LR3-E29                 Bandit M3                                    VERIFIED

  LR3-E30                 Bandit M3-fixed                              VERIFIED; E30-A comparison APPROVED

  LR3-E31                 Manual security                              APPROVED WITH LIMITATIONS

  LR3-E32                 Claims register                              APPROVED; local save student-confirmed

  LR3-E32-A/B             Git verification / P6 archive                VERIFIED FOR BLOCK A

  LR3-E33                 Final pytest                                 VERIFIED

  LR3-E34                 Final Ruff                                   VERIFIED

  LR3-E35                 Final Git                                    VERIFIED ON CANDIDATE

  LR3-E36                 Final tag                                    PENDING
  ------------------------------------------------------------------------------------------------------------------

## 10. Issues and review register

  -----------------------------------------------------------------------------------------------------------------
  ID                      Issue                                  Status
  ----------------------- -------------------------------------- --------------------------------------------------
  ISS-LR3-001             Contract baseline mismatch             OPEN KNOWN LIMITATION

  ISS-LR3-002             Python differs from LR2                CONTROLLED LIMITATION

  ISS-LR3-003             Starlette warning                      KNOWN NON-BLOCKING

  ISS-LR3-004             Coverage measurement                   CLOSED VERIFIED

  ISS-LR3-005             Bandit baseline                        CLOSED VERIFIED

  ISS-LR3-006             Real baseline defects                  None detected by T1; absence NOT VERIFIED

  ISS-LR3-007             Mutation leakage                       ISOLATION VERIFIED, ongoing

  ISS-LR3-008             Freeze integrity                       PRESERVED, ongoing

  ISS-LR3-009             Actual team                            RESOLVED SOLO

  ISS-LR3-010             Thinking effort                        NOT VERIFIED

  ISS-LR3-011             Authentication                         KNOWN LIMITATION

  ISS-LR3-012             Instructor approval of contract B      NOT VERIFIED

  ISS-LR3-013             Solo approval                          OPEN

  ISS-LR3-014             Environment identity                   VERIFIED WITH LIMITATION

  ISS-LR3-015             Annotated tag vs peeled commit         CLOSED VERIFIED

  ISS-LR3-016             Extra colorama                         OPEN KNOWN LIMITATION LOW

  ISS-LR3-017             Coverage JSON parsing                  CLOSED VERIFIED

  ISS-LR3-018             PowerShell stderr NativeCommandError   CLOSED NON-BLOCKING

  ISS-LR3-019             Mixed PowerShell log encoding                KNOWN LIMITATION LOW

  ISS-LR3-020             Unexpected infrastructure errors             OPEN KNOWN LIMITATION

  ISS-LR3-021             Exhaustive HTTP leakage verification         OPEN VERIFICATION LIMITATION

  REV-P2-01               Incomplete raw export                  CLOSED CODE RECOVERED; provenance limitation

  REV-P2-02               updated_at oracle                      OPEN KNOWN LIMITATION

  REV-P2-03               Actual AI case count/fixture           STATICALLY VERIFIED; runtime subsequently passed

  REV-P2-04               Collection/runtime                     VERIFIED

  REV-P2-05               CRLF/LF hashes                         CLOSED VERIFIED

  REV-P3-01               M3 commit initially missing            CLOSED VERIFIED

  REV-P4-01               Source path comparison                 CLOSED VERIFIED
  -----------------------------------------------------------------------------------------------------------------

## 11. AI activity register (consolidated)

Усі записи: GPT-6.2, ChatGPT Web, Chat-only, thinking effort NOT VERIFIED. Нуль агентних задач. Не підміняти фактичний журнал вигаданими ID або кількістю звернень.

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Stage                    Activity                                                                                         Result
  ------------------------ ------------------------------------------------------------------------------------------------ -------------------------------------------------------------------------
  P0                       Planning, baseline mismatch, mutation design                                                     Decisions D01--08

  P1                       Preparation, baseline review, coverage/Bandit, gap analysis                                      Control A

  P2                       Prompt, initial generation, incomplete export review, static review, approval/student guidance   8 AI cases; 5 substantive interactions through P2.3 final/P2.4 guidance

  P2                       Student implementation assistance                                                                13 AI-assisted cases; actual separate calls to reconcile

  P2                       T1 review, freeze, EOL diagnosis                                                                 Control B; actual calls to reconcile

  P3                       Mutation preparation, AI control utility, diagnosis, evidence review                             Control C; final review 1 substantive call

  P4                       Procedure, REV-P4-01 diagnosis, RUN-01 review, final review                                      4 recorded substantive interactions; no new tests/fixes

  P5                       Plan and student hypothesis request                                                              No implementation

  P5.1/P5.2                Hypothesis review, Skill diagnosis, one proposed patch                                           1 substantive interaction; 0 applied patches

  P5.3                     Approved repair procedure and archive review; 2 substantive interactions; 1 student-applied patch; 0 agent tasks; 0 test edits

  Protocol consolidation   Prior request                                                                                  Documentation only
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Загальну кількість фактичних звернень звірити з повною історією та docs/ai-log.md у P7. Не стверджувати дотримання бюджету 8--15 без звірки. Окремо розкрити додаткову AI-assisted реалізацію ST-T02--04.

## 12. Control gates and handoff

  Stage        Status                            Gate
  ------------ --------------------------------- ------------------------
  P0           COMPLETED WITH LIMITATIONS        Approved
  P1           COMPLETED WITH LIMITATIONS        A PASSED
  P2           COMPLETED WITH LIMITATIONS        B PASSED
  P3           COMPLETED --- APPROVED            C PASSED
  P4           COMPLETED --- APPROVED            D PASSED
  P5.1         COMPLETED --- APPROVED            ---
  P5.2         COMPLETED --- APPROVED            Human approval recorded
  P5.3         COMPLETED --- APPROVED            15 PASS (mixed evidence)
  P5.4--P5.6   COMPLETED --- APPROVED            Student approved
  P5.7         COMPLETED --- APPROVED            E PASSED (13/13)
  P6.1--P6.2   COMPLETED --- APPROVED            10/10 PASS
  P6.3--P6.4   COMPLETED WITH LIMITATIONS        Student approved
  P6.5         COMPLETED WITH LIMITATIONS        F PASSED (13/13)
  P7.1--P7.2  COMPLETED --- APPROVED             8/8 PASS
  P7.3--P7.4  COMPLETED --- APPROVED             G PENDING
  P7.5        COMPLETED --- VERIFIED             15/15 PASS
  P7.6--P7.7  PENDING                          G PENDING

Наступна дія: зберегти актуалізовані документи та фінальний архів, погодити Control G. Не змінювати frozen tests, Skill, dependencies або protected refs. Release лише після Control G.

## Appendix --- Available primary evidence fingerprints

SHA256 файлів, доступних під час консолідації (не Git blob IDs).

  --------------------------------------------------------------------------------------------------------------------------------
  File                                                        SHA256
  ----------------------------------------------------------- --------------------------------------------------------------------
  LR3_Mini_Issue_Tracker_Testing_Debugging_Security(2).docx   `210afde9755546083cb8763d636ab0b6f007073230f7502b857745dff0c09b45`

  bandit-r0.json                                              `1fbfe44d0873ed031655c23e277fb6133e5d9907c84754802e61c0b833758ff7`

  bandit-r0.txt                                               `1c2c0293a02c57433f0e4f26c7e558cb26ee40fb136e7d20931a290c15744f07`

  coverage-t0.json                                            `ed966dbbd1cac6c27aa0c5bf4f84b0922cb6ed88201bdf32babcd6dea897effc`

  coverage-t1.json                                            `e195782258e0227f8ab421cebaafce80645c8ffac2a16546942b42f5d48cfb2a`

  mini-help-desk(1).zip                                       `1e2ff2c4894c32c3bdcb6457596ba92ea8fb26ad081b81614fc2e4149c03a42d`

  p1-preparation.txt                                          `bbd0fa48478e2830e3ac12366eba967b1ab74b0d369d79aba3343ba911185724`

  p3-evidence.zip                                             `81f74b47dc099904654af97ecfaf72e430d8496c5b91f3d554a77e46919c125c`

  p4-evidence.zip                                             `76497eb11788bcd2473dbb7c962ad6b57cadb03c3b686447737ec08cf44a9337`

  t-ai-code-raw.py                                            `2f4e6b6a6fa5743e40a4f6bfce756ac7cc1f17aa8b57ccf1969765f5e51e1729`

  t-ai-draft.txt                                              `6d4e55bb131e153d67a8922275a08b940884faae8b8df528f17a65bba8e003d6`

  t0-collection.txt                                           `57116f6f3f594c559078cff01c9d489e1db17baae553dd0843559dde9d3ae334`

  t0-coverage.txt                                             `3e6810f0748bf29109f00c090e72ee06d4c35a889a7e8b94781dc9f3b24493c7`

  t0-run.txt                                                  `845cef676607f2cdadd896b8dfce4f0f2d7fb51c5febc63e6676780765d2b260`

  t0-t1-comparison.txt                                        `cb6d8aa69030825a5b72cd9e6fc6715ebd6703c87fc872a94da6ca8fcb0cf184`

  t1-collection.txt                                           `68477ae469ee6b59b52ce84def82524efbc60a99a3bb2354109ac6f04ba5d744`

  t1-freeze.txt                                               `17e025336a44559278250636e917f6b010c877b46b05fefccc71952880678b2a`

  t1-hash-verification.txt                                    `55f2824c85d70ad4fc78b567d5ee658e59f87d4aa3c5a61d4393afb6ad4a9aeb`

  t1-run.txt                                                  `576ba4512de361066ed329a9ab02ea20d0232b10c7518992bbbc6d6d067937ed`

  test_lr3_student(1).py                                      `97de9d5ab94575e71cd169ccd853430bb793c713897beac8a9df9a26664faa6d`
  --------------------------------------------------------------------------------------------------------------------------------


P5.3 archive SHA256: `faddf3a970d3af9e80c77d94ece7c70b4c4fa9779a554b60297e9f7fe620c505` (`m1-evidence.zip`).

P5.5 archive SHA256: `f6f25f78dd170466610354b7eac2aa5819820d98b05f775891b2cdb72b73aae3` (`m3-evidence.zip`).

AI log supplement: P5.4/P5.5 preparation and archive review: 2 substantive interactions, 0 agent tasks, 1 student-applied repair, 0 test edits; thinking effort NOT VERIFIED. Total calls reconcile at P7.


P6 AI log supplement (GPT-6.2, ChatGPT Web, Chat-only, thinking effort NOT VERIFIED): plan after Control E; P6.1--P6.2 procedure (1 substantive interaction), archive review (1), P6.3--P6.4 review/CSV (1), P6.5 final review/protocol (1). Plan separately recorded; total actual calls reconcile at P7. Zero agent tasks, app/test/Skill/dependency edits. Final docs/ai-log.md not yet edited.

p6-evidence.zip SHA256: `69320c8e34d4f1f57f043f8f87da2974230497671e23d6b648f86f227130350f`.

claims-register.csv SHA256: `79c629674dc207902b1949dd59620c83debbd8d912dd7de389d19330551c7707`.


## 13. P7 --- Final Integration & Documentation

### P7.1–P7.2 — Block A

COMPLETED --- APPROVED (8/8), student approval recorded. Local report 23.12.2026 00:21:23. Integration commit `a10a20a8ba869e921132591e0d599a954ebc8ca1`; branch lr3/integration. Frozen T1 tree `a6f6caaf37e6c74ed2918c440e8aaaa251a7f4ad`; only two test files added. Eight protected refs unchanged; R0 app, Skill, lock, LR1/LR2 docs PASS per local report. 36 copied evidence files, 304644 bytes; SHA256 copy check PASS. Status ?? reports/. No merge/push/tag.

REV-P7-01 ai-test-review.csv and REV-P7-02 mutation-matrix.csv: CLOSED --- RECOVERED from approved results; not original byte-identical documents. REV-P7-03 final T1 run CLOSED --- VERIFIED; REV-P7-04 local evidence review CONFIRMED by student in candidate report; public disclosure review remains recommended. Filename check is not secret scanning. Evidence E35-A: p7-integration.txt, VERIFIED FROM LOG; no independent local execution.

### P7.3–P7.4 — Block B

COMPLETED --- APPROVED by student. lab-03.md created; ai-log.md appended to original LR2 archive content; traceability.csv preserves eight historical rows and adds 20 AC-level CONTRACT-LR2 rows plus future FR-08. Existing LR1 files not changed. Exact current local docs not independently inspected: compare archive-based replacements before copying. AI log groups are not call counts; available records exceed recommended 8–15, exact total NOT VERIFIED without full history. No new tests/scans or Git operations. Initial report used pending markers; E33/E34/E35 now obtained in P7.5; E36 pending.

### Handoff

P7.5 completed; see update below. Control G and release remain PENDING.

P7 integration log SHA256: `d33341bbf37cafd38edafde1c947e5aea2e33cff3b15b1690c39cdb3219bd306`.

### P7.5 — Final Verification (23.12.2026 01:15:58)

COMPLETED --- VERIFIED, 15/15 checklist PASS based on supplied evidence and local report. Candidate `5fc3493e42a66f203772553a783e5f221e65d2ac`, tree `c6509b3452fd72d7602bd09b65748f868b288f07`, frozen tests tree `a6f6caaf37e6c74ed2918c440e8aaaa251a7f4ad`. Exact 43 node IDs match original T1 collection, final collection, node list and XML. Pytest 43 passed, 0 failed/errors/skipped, 1 known Starlette warning, 5.69 s, exit 0. Ruff E4,E7,E9,F,I exit 0; pip check PASS; Python 3.11.1, pytest 9.2.0, Ruff 0.17.8. Local report confirms eight protected refs, R0, Skill, dependencies, LR1 docs, clean status. No mutation or repair commit integrated.

REV-P7-05 missing traceability, 06 lab-03 whitespace, 07 patch whitespace, 08 raw draft whitespace, 09 raw draft SHA mismatch, 10 Git normalization, 11 stale index: CLOSED --- VERIFIED. Original draft restored; local `reports/lr3/.gitattributes` (`* -text`), renormalization and scoped Git diff check outside reports/lr3/. 36 manifest records, 35 immutable SHA256 matches (protocol intentionally updated), 38 working/index blobs match; committed blobs match per local report. No global Git configuration changes.

Evidence archive: [lr3-final-verification-20261223-011436.zip](lr3-final-verification-20261223-011436.zip), SHA256 `5cd2abc838c4d2930d03ef66784ded5a873224e04ba1462b11a7d63f661ea8fd`; CRC PASS, 10 files. E33-A/B/C/D: final-collection.txt, final-node-ids.txt, final-pytest.txt, final-pytest.xml; E34: final-ruff.txt; E35-B/C/D/E/F: final-verification.txt, evidence-integrity.csv, evidence-index.csv, environment.txt, pip-check.txt. E35-A: p7-integration.txt. E36: PENDING. Local Git operations not independently executed by AI.

### P7.6 — Minimal finalization / Control G

READY FOR STUDENT REVIEW. Student requested minimal documentation update and no repeated experiments. v1.5 updates lab-03.md, ai-log.md and protocol.md; traceability and all code/tests remain unchanged. Save the final archive without modifying bytes. Before release verify documentation-only commit, identical code/tests/configuration/dependencies to tested candidate, clean status and student approval. Historical P7.5 results refer to candidate, not a later commit. Control G PENDING; main merge, push and lab03-verified tag NOT EXECUTED. Existing limitations remain; no new coverage, Bandit or mutation runs. Public archive includes local path and hostname metadata; review before publishing.
