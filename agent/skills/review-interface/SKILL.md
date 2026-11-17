---
name: review-interface
description: Ревʼю реалізації інтерфейсу в коді (HTML, CSS, JS/React) — форми, навігація, touch, доступність, стани даних, контент, тема. Знахідки — таблиця Before | After | Why з file:line, у кінці вердикт Approve або Block. Рух і анімації не перевіряє: для них review-motion.
---

<!-- paths-anchor -->
## Де що лежить (скіл підключений глобально)
Скіл запускається з будь-якої папки, тому відносні шляхи нижче рахуй **не від поточної папки**, а від коренів:
- `DESIGNER_MAN` = `/Users/vladimirus/Documents/Claude/Projects/designer-man` (knowledge/, agent/, reviews/, capture.mjs, viewer/)
- `FRONTENDER_MAN` = `/Users/vladimirus/Documents/Claude/Projects/frontender-man` (knowledge/, agent/skills/*/scan.sh, STANDARDS.md)
- `PORTFOLIO` = `/Users/vladimirus/Documents/Claude/Projects/portfolio` (DESIGN.md, CONTENT.md, BACKLOG.md, src/, cases.json)

Шлях без префікса в цьому скілі — від `FRONTENDER_MAN`. Шлях `../designer-man/…` чи `../frontender-man/…` — від відповідного кореня вище. Якщо потрібної папки немає серед доступних у сесії, спершу `request_directory`; не шукай бази в поточній папці й не вгадуй їх.

# review-interface

_Основа перевірок — Vercel Web Interface Guidelines (MIT, © Vercel), [AGENTS.md](https://github.com/vercel-labs/web-interface-guidelines/blob/main/AGENTS.md), переказані й привʼязані до бази frontender-man. Формат ревʼю — як у review-motion (адаптовано з emilkowalski/skills, MIT)._

Скіл робить одну річ: ревʼю реалізації інтерфейсу. Рух, переходи й анімації — до `review-motion`; візуальний дизайн (композиція, колір, типографіка) — до designer-man. Не пише фічі і не править несуміжне.

## Звідки правила (гібрид)

- **Смак власника:** `../designer-man/knowledge/taste.md`, розділ «Код і рух». Порушення познач «смак:», вони не блокують Approve.
- **Чекліст** — `knowledge/checks/candidates.md`. Кожна перевірка має id `cand-…`, серйозність і основу.
- **Правило рівня B** (основа — id на кшталт `fm-004`, `rs-005`): відкрий `knowledge/principles/<тема>.md`, знайди запис за id (`grep -n "id:\*\* rs-005" knowledge/principles/*.md`) і бери «Правило» та «Як перевірити» звідти. Цитуй id у Why.
- **Правило рівня C** (основа — C): точні значення в [STANDARDS.md](STANDARDS.md). У Why познач «C».
- Якщо база і STANDARDS розходяться — перемагає база (B).

## Порядок роботи

1. **Скан.** `bash agent/skills/review-interface/scan.sh <файли або папки>`. Це кандидати, а не вердикт: кожен перевір у коді.
2. **Прохід по чеклісту** в порядку блоків: form → nav → touch → a11y → state → content → theme → perf. Ранні блоки важливіші: недоступна дія робить косметику неважливою.
3. **Значення** — з principles (B) або STANDARDS.md (C). Не наближай.
4. **Звіт.**

## Формат відповіді

### Частина 1 — таблиця знахідок (обовʼязково)

Один рядок на проблему. У Before першим іде `file:line`, у Why — id перевірки й основи.

| Before | After | Why |
| --- | --- | --- |
| `Login.tsx:31` `<input type="email">` | `<input type="email" name="email" autocomplete="email">` | cand-form-01 / fm-004: WCAG 1.3.5, автозаповнення й менеджери паролів |
| `Nav.tsx:12` `<div onClick={() => router.push('/pricing')}>` | `<Link href="/pricing">` | cand-nav-01 (C): немає клавіатури, Cmd-кліку, нової вкладки |
| `layout.html:5` `maximum-scale=1` | прибрати; полям дати `font-size: 16px` | cand-touch-02 / rs-001: блокування масштабу — поріг доступності |

### Частина 2 — вердикт (обовʼязково)

Групуй решту коментарів за серйозністю: critical → major → minor → polish (порожні пропускай).

- **Block** — є хоч одна `critical`, або `major` з простим виправленням і без названої причини.
- **Approve** — лише `minor` і `polish`.

Окремо напиши, що перевірено з коду, а що потребує реального пристрою (iOS Safari: зум на фокусі, VoiceOver; Android: TalkBack, клавіатура).
