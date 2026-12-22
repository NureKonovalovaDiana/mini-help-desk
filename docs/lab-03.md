# Лабораторна робота №3 — Testing, Debugging & Security

**Mini Help Desk | Штучний інтелект у програмній інженерії**
**Стан:** P7.5 COMPLETED — VERIFIED; Control G та реліз очікують погодження.

## 1. Мета та базова версія

Мета — оцінити здатність успадкованих і розширених тестів виявляти контрольовані дефекти, перевірити виправлення та безпеку. Стек: Python 3.11.1, FastAPI, Pydantic, SQLite 3.39.4, Pytest 9.2.0, Coverage 7.18.0, Bandit 1.9.4, Ruff 0.17.8, Git. ChatGPT GPT-6.2, chat-only; локальні дії виконувала студентка.

| Версія | Хеш |
|---|---|
| lab02-implemented (annotated tag object) | `60998c9fcbcee19f2bf4ec34c8c0a83144ff4069` |
| R0 / T0 (peeled commit) | `a7f742949b5ad78bf3971cd5862791fbc8251f45` |
| R0 / frozen T1 | `869ae6f412c0b29cc3cd4306a610d5b78bf45d81` |
| Інтеграція T1 | `a10a20a8ba869e921132591e0d599a954ebc8ca1` |
| Перевірений кандидат P7.5 | `5fc3493e42a66f203772553a783e5f221e65d2ac` |

CONTRACT-LR2 (`docs/`) використано як експериментальний oracle, SPEC-LR1 (`docs/lab01/`) збережено як нормативну специфікацію. Розбіжності: requester/category, ролі, переходи OPEN→CLOSED, PATCH закритих заявок, timestamps. Погодження викладачем не підтверджено. Деталі — [протокол](../reports/lr3/protocol.md), ISS-LR3-001.

## 2. Формування T1 та метрики

T0: 21 випадок. AI запропонував 8 тестів; 7 ACCEPTED, 1 ACCEPTED WITH LIMITATION (AI-T08 не доводить refresh updated_at). Студентський ST-T01 — 1 випадок з методичною допомогою; ST-T02–04 — 13 AI-assisted випадків. Тести заморожено до мутацій. Рішення — [AI review](../reports/lr3/ai-test-review.csv), [AI-журнал](ai-log.md), [трасування](traceability.csv). Повнота основних 20 AC підтверджена вибраними сценаріями, не всі 44 AC ЛР1.

| Метрика на R0 | T0 | T1 |
|---|---:|---:|
| Pytest cases / passed | 21/21 | 43/43 |
| Line coverage | 230/238 = 96,64% | 237/238 = 99,58% |
| Branch coverage | 29/32 = 90,62% | 32/32 = 100% |
| Час coverage-прогону | 3,70 с | 7,61 с |
| Mutation Score | 1/3 = 33,33% | 3/3 = 100% |

Приріст LC 2,94 в.п., BC 9,38 в.п., mutation score 66,67 в.п. Непокритий рядок T1: app/main.py:26 (health). Час — одиничні coverage-прогони в тому самому середовищі, не benchmark. JSON: [T0](../reports/lr3/coverage-t0.json), [T1](../reports/lr3/coverage-t1.json).

## 3. Контрольовані мутації

Три незалежні копії від R0; контрольні запити в тимчасових БД підтвердили відмінності. Усі шість запусків валідні, без пропусків; T1 не змінювався.

| Мутація | T0 PASS/FAIL | T1 PASS/FAIL | Тест-виявлювач |
|---|---|---|---|
| M1 | 20/1 | 42/1 | T10 (обидва набори) |
| M2 | 21/0 | 42/1 | AI-T01 |
| M3 | 21/0 | 42/1 | AI-T02 |

[Матриця](../reports/lr3/mutation-matrix.csv), [контрольні запити](../reports/lr3/p3-evidence.zip), [шість запусків](../reports/lr3/p4-evidence.zip). DETECTED — тест проходить R0 і падає через цільовий дефект. T0 не виявив M2/M3; T1 виявив усі три, не доводячи відсутності інших дефектів.

## 4. Картки дефектів

**M1 — заборонене повторне відкриття.** FR-05/AC-05-02 (SPEC-LR1 FR-04/AC-04-04). M1 `9b02006e0b8867a7b36cce1a5616faaf86eddfaf`; fixed `97ee6f405cf75a4b438b37fa9806a45442504f21`. R0: 409, GET CLOSED; M1: 200, GET OPEN. Власна гіпотеза: некоректна перевірка переходу в service. AI локалізував зайвий OPEN у ALLOWED_TRANSITIONS[CLOSED]. Skill tracker-slice v1 із lab02-implemented, Slice B, chat-only; студентка застосувала мінімальний патч лише app/services.py. T10 до патча: 200 замість 409; після: PASS (409 і GET CLOSED); повний T1 двічі 43/43. [Diff, логи та Ruff](../reports/lr3/m1-evidence.zip).

**M2 — частковий запис.** FR-03/AC-03-02, FR-04/AC-04-03; SPEC-LR1 FR-03/AC-03-04. M2 `c40f48f1f9f149b60a923e2fdbb74512408ffc2b`. PATCH priority=high, assignee_id=999 повертає 422 на R0 та M2. До PATCH: medium, assignee_id=2. GET R0: medium, 2; GET M2: high, 2 (updated_at незмінний). AI-T01 падає на порівнянні повного стану. Власна гіпотеза й аналіз AI: ранній UPDATE/COMMIT до перевірки виконавця. Повна валідація до запису, єдина транзакція, commit лише при успіху; rollback не скасовує попередній commit. Repair M2 не вимагався. Докази E14/E19/E28 у протоколі.

**M3 — SQL title interpolation.** FR-01/AC-01-01, FR-02/AC-02-02, NFR-04. M3 `2424a02844af5b779ae0766029763b9e420f59a5`; fixed `0f6a8c2161d9ac632e1762ffd210478733735f49`. R0: Save button і O'Brien — 201 та точний GET; M3: звичайна назва збережена, апостроф — 500 у контрольному запиті. Власна гіпотеза: title вставлено в SQL. AI підтвердив f-string; AI-T02 падає з sqlite3.OperationalError near Brien. Патч повернув дев'ять placeholders і payload.title у tuple. Той самий тест PASS, точні POST/GET назви; повний T1 двічі 43/43. [Diff, логи та Ruff](../reports/lr3/m3-evidence.zip). Успішну SQL injection не демонстрували.

## 5. Безпека та перевірка тверджень

Bandit 1.9.4, однаковий scope app/, без глобальних виключень.

| Звіт | Commit (повні хеші вище) | Findings |
|---|---|---:|
| [bandit-r0.json](../reports/lr3/bandit-r0.json) | a7f7429 | 0 |
| [bandit-m3.json](../reports/lr3/bandit-m3.json) | 2424a02 | 1 |
| [bandit-m3-fixed.json](../reports/lr3/bandit-m3-fixed.json) | 0f6a8c2 | 0 |

B608, app/services.py:53, MEDIUM severity/confidence, CWE-89: небезпечна побудова SQL; підтверджено оглядом коду та тестом, усунено параметризацією. Нуль findings не гарантує безпеки. Manual review: 7 PASS, 2 PARTIAL (неочікувані infra errors, витік технічних деталей), 1 KNOWN LIMITATION (немає auth). [Реєстр висновків](../reports/lr3/claims-register.csv): AI 7 confirmed/0 refuted/0 not verified, precision 7/7; Bandit 1/0/0, precision 1/1. Вибірка мала, AI отримав симптоми; це не незалежне виявлення чи recall. Control F 13/13, P6 погоджено з обмеженнями.

## 6. Інтеграція та фінальна перевірка

P7.1–P7.2 погоджено: cherry-pick лише двох тестових файлів, app/ відповідає R0, tests tree `a6f6caaf37e6c74ed2918c440e8aaaa251a7f4ad`, Skill/lock та попередні docs збережено. 36 доказів, 304644 байти, SHA256 копій збігаються; [інтеграційний лог](../reports/lr3/p7-integration.txt). Мутації та repair commits окремо. Реальних дефектів R0, що потребували інтеграції патча, не виявлено.

| Фінальна дія | Статус |
|---|---|
| Pytest на кандидатові P7.5 | 43 PASS, 0 FAIL/ERROR/SKIP; 1 відоме попередження; 5,69 с; exit 0 |
| Ruff E4,E7,E9,F,I; pip check | PASS |
| Git diff check (поза reports/lr3/), clean status | PASS |
| Первинні докази / Git index | 35/35 SHA256; 38/38 blobs |
| Control G, main, GitHub, lab03-verified | PENDING |

Фінальна перевірка 23.12.2026 01:15:58: [архів доказів](../reports/lr3/lr3-final-verification-20261223-011436.zip). Точний склад 43 тестів підтверджено. R0, frozen T1, Skill, залежності та docs/lab01 збережено за локальним Git-звітом. `reports/lr3/.gitattributes` з `* -text` зберігає байти доказів; перевірка пробілів виключає цей каталог, натомість перевірено SHA256 та Git blobs. REV-P7-05–11 закрито. Тестування виконано на кандидатові, а не на майбутньому документаційному коміті.

## 7. Висновки та обмеження

T1 підвищив покриття і виявлення контрольованих дефектів; M1/M3 виправлено на окремих копіях, M2 пояснено. Збережено відмінності контрактів, індивідуальне виконання без незалежного рецензента, додаткові AI-assisted тести, неповний первинний TXT, різницю Python від ЛР2, extra colorama та відоме Starlette warning. Бюджет AI перевищено за доступними записами; точна кількість не підтверджена. Погодження викладачем не встановлено. Немає auth, повної перевірки coercion/infra/leakage або гарантії production security. Технічна перевірка P7.5 пройдена; завершення релізу залежить від Control G та P7.7. Деталі та первинні докази — у [протоколі](../reports/lr3/protocol.md).
