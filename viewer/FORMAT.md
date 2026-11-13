# Формат вʼювера менів

_Єдиний формат для designer-man, frontender-man і career-man (зафіксовано 2026-11-13). Цей файл — частина спільного ядра: однаковий у всіх трьох репозиторіях._

## 1. Ядро і локальні файли

| Файл | Що це | Де правити |
|---|---|---|
| `viewer/build.py` | збирач: markdown → HTML з вбудованими даними | лише designer-man |
| `viewer/template.html` | інтерфейс вʼювера | лише designer-man |
| `viewer/FORMAT.md` | цей формат | лише designer-man |
| `viewer/sync.py` | синхронізація і перевірка ядра | лише designer-man |
| `.githooks/pre-commit` | хук перевірки ядра | лише designer-man |
| `viewer/config.json` | назва, розділи, тексти, документи | у своєму репо |
| `viewer/extension.py`, `viewer/extension.html` | необовʼязкове розширення (career-man: вакансії) | у своєму репо |
| `viewer/index.html`, `viewer/public.html` | збірка | генерується |

**Як змінити ядро.** Правиш у designer-man → `python3 viewer/sync.py` (копіює в `sync_targets`) → у кожному репо `python3 viewer/build.py` і коміт. Pre-commit хук (`git config core.hooksPath .githooks`) не пропустить:
- у designer-man — коміт, що змінює ядро, поки інші репо не синхронізовані;
- в інших репо — коміт, що змінює ядро інакше, ніж в еталоні.

Коміти без змін ядра (щоденний дайджест, курація) хук не зупиняє. Ручна перевірка: `python3 viewer/sync.py --check`.

## 2. Контракт записів

Записи — у `knowledge/<папка>/<slug>.md`. Перший рядок `# <назва теми>`, далі вступ, далі записи. Парсер (`build.py`) читає:

| Що | Формат | Обовʼязково |
|---|---|---|
| Запис | `### Назва` | так |
| Id | `- **id:** <префікс>-<NNN>` | так (інакше `<slug>-NNN`) |
| Рівень | `- **рівень:** A \| B \| C` | у principles так; у референсах немає |
| Статус | `- **статус:** active \| watch \| deprecated` | ні (за замовчуванням active) |
| Дата | `- **додано / перевірено:** YYYY-MM-DD / YYYY-MM-DD` або `**перевірено:**` | так |
| Звірка | `- **звірено:** так \| ні` | так; `ні` показується міткою «не звірено» |
| Тип | `- **тип:** міф \| поріг \| ремесло` | ні |
| Серйозність | `**серйозність:** critical \| major \| minor \| polish` | для перевірок |
| Джерела | `- **джерела:** [назва](url), …` або `- **походження:** …` | так |
| Категорія | `- **категорія:** натхнення` | для референсів |
| Правило | `**Правило.** …` — перше речення стає підсумком у списку | так |
| Перевірка | `**Перевірка.**` або `**Як перевірити.**` — виділяється блоком | так |
| Група | `## Назва групи` між записами | ні |

Метадані можна писати й в один рядок: `- **id:** cand-int-06 · **рівень:** A · **серйозність:** major`. Рядки метаданих прибираються з тіла запису й показуються окремо.

**Типи записів.**
- `міф` — спростування поширеного хибного уявлення, заголовок «⚠️ Міф: …».
- `поріг` — перевірка, яку свідомо порушити не можна; провал — Block.
- `ремесло` — перевірка якості виконання з окремим балом.

## 3. Розділи (`sections` у config.json)

Кожен розділ — папка в `knowledge/` і `kind`. Порядок у config — порядок у меню.

| kind | Що | Приклад |
|---|---|---|
| `foundation` | фундаментальні теми (`slugs` — які й у якому порядку) | designer-man: composition, gestalt, laws-of-ux |
| `topic` | теми практик (`exclude` — без фундаменту; `order` — фіксований порядок з порожніми місцями) | усі |
| `checks` | перевірки для ревʼю (`reviews: true` — показати сторінку звітів) | designer-man, frontender-man |
| `references` | референси «натхнення», без рівня | designer-man, frontender-man |
| `playbooks`, `consulting` | розділи career-man | career-man |

Опції розділу: `label`, `dir`, `slugs`, `exclude`, `order` (`{slug: назва}`), `first`/`last` (slug-и на початок/кінець), `readme: true` (не пропускати README.md), `home` (смуга на головній: `{"text": "@list" | "@fill" | "свій текст", "title", "pending"}`).

`practice_kinds` — які розділи рахуються «практиками» в статистиці (за замовчуванням `foundation` і `topic`).

## 4. Inbox

`knowledge/inbox/YYYY-MM-DD.md` або підпапки `knowledge/inbox/YYYY-MM-DD/*.md`. Рядок у списку: назва файлу і перший рядок під `## <summary_heading>` (або перший нетекстовий-заголовок рядок). `inbox.searchable: true` додає записи `###` з inbox у пошук з префіксом `i-`. Inbox тільки дописувати.

## 5. Ревʼю і публічна збірка

- `reviews/<slug>/review.json` + `report.html` поруч. Поля, які читає вʼювер: `title`, `date`, `scores.overall`, `flow[]`, `findings[]`, `rating.score`.
- `python3 viewer/build.py --public` (сумісно: `--public-only`) — без ревʼю, приватних документів (`private_docs`) і приватних даних розширення. Якщо в config є `public_out`, публічна збірка пишеться туди (career-man: `viewer/public.html`).

## 6. config.json

| Ключ | Що |
|---|---|
| `name`, `tagline` | назва бази й підпис для скрінрідера |
| `theme_key` | ключ localStorage для теми (зараз спільний `dm-theme`) |
| `search_placeholder`, `search_example` | підказка пошуку і приклад id |
| `levels` | підписи рівнів A/B/C |
| `practice_kinds`, `sections` | див. розділ 3 |
| `inbox` | `summary_heading`, `searchable`, `lead`, `empty`, `home_empty` |
| `texts` | `topic_empty`, `reviews_lead`, `reviews_empty` |
| `docs`, `private_docs` | `[{path, slug, title}]` — сторінки «Проєкт» |
| `public_out` | файл публічної збірки |
| `sync_targets` | лише в еталоні: куди копіювати ядро |
| `core_master` | в інших: шлях до еталона |

## 7. Розширення

- `viewer/extension.py` з функцією `extend(data, ctx)`; `ctx`: `root`, `know`, `public`, `parse`, `doc`, `strip_md`. Може додати свої ключі в `data`.
- `viewer/extension.html` з блоками `<style>` і `<script>` (теги — з початку рядка); ядро вставляє їх у шаблон. Скрипт бачить функції ядра (`esc`, `plural`, `md`, `route`, `pageMissing`) і реєструється в `EXT`:
  - `EXT.routes.<ключ> = (a, b) => html` — сторінка `#/<ключ>/a/b`;
  - `EXT.nav.push(link => html)` — пункти в групі «Щоденник»;
  - `EXT.stripes.push(stripe => html)` — смуги на головній.
  - `route.announce = "…"` у сторінці — текст для скрінрідера (живий регіон ядра).

## 8. Інтерфейсні правила ядра

Зафіксовано за ревʼю 2026-11-13 (`review-interface`, `review-motion` у frontender-man):
- Hover-стилі лише в `@media (hover: hover) and (pointer: fine)`; на сенсорі цілі ≥ 44px і шрифт полів 16px (`@media (pointer: coarse)`).
- `touch-action: manipulation` на `a`, `button`; `overscroll-behavior: contain` на меню і прокручуваних блоках.
- Skip-link видимий у фокусі; закрите мобільне меню не фокусоване (`visibility: hidden`), відкрите робить `main` інертним; перехід посиланням переносить фокус у `main`.
- Лічильники й результати пошуку озвучуються через постійний `#live` (`role="status"`).
- Рух: меню і затемнення — 300 мс, `cubic-bezier(0.32, 0.72, 0, 1)`, разом; шеврон — 200 мс, `cubic-bezier(0.77, 0, 0.175, 1)`; більше нічого не анімується. `prefers-reduced-motion: reduce` — без переходів.
- Тема: системна за замовчуванням, вибір у localStorage, кнопка називає дію («Увімкнути темну тему»); `color-scheme` для обох тем.
- Назва бази, id і код — `translate="no"`.
