# component-libraries

_Бібліотеки компонентів: як реалізовано й підключається (категорія «натхнення»). Формат — templates/reference.md. Рішення й патерни — у `designer-man/knowledge/libraries/`; жодного запису без URL._

### Bencho: копіювані React 19 блоки з framer-motion

- **id:** ref-cl-001
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-11-19 / 2026-11-19
- **звірено:** так
- **джерела:** [Docs](https://bencho.dev/docs), [GitHub](https://github.com/cabralorenzo/bencho), [Licence](https://bencho.dev/licence)

**Правило.** Роздавай компонент як один файл + один CSS, що читає кольори зі змінних, а параметри відкривай як необовʼязкові props; тоді його можна скопіювати, а не ставити пакетом.

**Що подивитись.** Docs: Getting started, Theming, Sounds; README репозиторію (команда shadcn-реєстру).

**Як це зроблено.** Блок написаний для React 19; пакета й провайдера немає. Зазвичай залежить від `framer-motion` і `lucide-react`. Кольори — змінні `--ink`, `--ink-2…5`, `--ink-rgb`, `--fill-slab`, `--fill-on`, `--card`, `--surface-2/3`, `--font-ui` з `tokens.css`; темна тема через `data-theme="dark"` або системну. Для Next.js потрібен `"use client"`. CSS має власний короткий префікс класів, тож із Tailwind не конфліктує. Через shadcn: `npx shadcn@latest add https://bencho.dev/r/<блок>.json`, змінні тоді з префіксом `--bencho-`. Звуки синтезує Web Audio API (`play("tick")`), лише після жесту користувача.

**Доступність.** Пошук за рядками в `blocks/**` публічного репозиторію (не аудит): reduced-motion (`prefers-reduced-motion` / `useReducedMotion`) знайдено у 37 із 48 блоків, `aria-`/`role=` — у 46 із 96 файлів, клавіатурні обробники — у 15. Повна перевірка не робилась; Pro-код недоступний.

**Продуктивність.** Не перевіряв.

**Ліцензія.** Безкоштовні блоки — MIT; Pro-блоки не можна передавати як такі, складати з них бібліотеку або MCP для інших і класти в датасети для навчання. У нашу базу код не копіюємо.

**Звʼязок із принципами.** ma-… (рух); перехресно з designer-man/knowledge/libraries/bencho.md (lib-bencho-000) і designer-man/knowledge/references/components.md (ref-comp-001).

### Transitions.dev: CSS-рецепти, CLI, агент оцінки руху

- **id:** ref-cl-002
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-11-19 / 2026-11-19
- **звірено:** так
- **джерела:** [GitHub](https://github.com/Jakubantalik/transitions.dev), [transitions.dev](https://transitions.dev/)

**Правило.** Віддавай рух як самодостатній CSS-рецепт: змінні на `:root`, правила під префіксом `t-*`, блок `@media (prefers-reduced-motion: reduce)`; ставиться через CLI.

**Що подивитись.** README: розділи про CLI, агентний скіл і ліцензію.

**Як це зроблено.** `npx transitions-dev add <назва>` (безкоштовні без акаунта), `--free` — усі безкоштовні, `list`; Pro — після входу через браузер. Скіл: `npx skills add Jakubantalik/transitions.dev`. Агент оцінки: `npx transitions-agent` (локально, без AI), у прикладі знаходить `transition: all`, жорстко зашиті тривалості, відсутній reduced-motion guard; GitHub Action оцінює PR. Це зі сторінки й README, не запускав.

**Доступність.** reduced-motion у кожному рецепті (README); інше не перевірено.

**Продуктивність.** Не перевіряв. Ліцензія: комерційне використання дозволене, перепродаж як бібліотеки — ні; CLI й агент MIT.

**Звʼязок із принципами.** ma-… (рух); перехресно з designer-man/knowledge/libraries/transitions-dev.md (lib-transitions-000).

### HextaUI: shadcn/ui на Base UI зі станами й Pro-блоками

- **id:** ref-cl-003
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-11-19 / 2026-11-19
- **звірено:** так
- **джерела:** [hextaui.com](https://hextaui.com/), [GitHub](https://github.com/preetsuthar17/hextaui), [Pro License](https://hextaui.com/legal/license)

**Правило.** Бери shadcn-підхід (джерело копіюється в проєкт) на Base UI й публікуй документацію ще й як Markdown з `llms.txt`.

**Що подивитись.** Головна: розділ «Open source», FAQ; docs/installation, docs/mcp.

**Як це зроблено.** Копіювання shadcn CLI; безкоштовні — MIT; Pro-блоки через приватний реєстр (shadcn CLI) з прикладом AI SDK у кожного блока.

**Доступність.** Самозвіт на сайті; мій пошук за рядками (components/ui і registry, перші 120 із 155 файлів): reduced-motion у 45, `aria-`/`role=` у 103, клавіатура у 22.

**Продуктивність.** Не перевіряв. Pro-ліцензія забороняє публікувати код і навчати на ньому моделі.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/hextaui.md (lib-hextaui-000).

### ObsidianUI: React 19, Tailwind v4, Motion, shadcn-реєстр

- **id:** ref-cl-004
- **категорія:** натхнення
- **статус:** watch
- **додано / перевірено:** 2026-11-19 / 2026-11-19
- **звірено:** так
- **джерела:** [GitHub](https://github.com/Atharvsinh-codez/ObsidianUI), [obsidianui.dev](https://www.obsidianui.dev/)

**Правило.** Дивись на окремі ефекти; каталог молодий, стабільність не доведена.

**Що подивитись.** Сторінка Components, docs/installation, docs/cli.

**Як це зроблено.** Next.js 16, React 19, Tailwind v4, TypeScript, Motion; поширення через shadcn-реєстр; MIT. Деталей коду не вивчав.

**Доступність.** Пошук за рядками (перші 150 із 218 файлів, включно з кодом сайту): reduced-motion у 53, `aria-`/`role=` у 73, клавіатура у 14.

**Продуктивність.** Не перевіряв.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/obsidianui.md (lib-obsidianui-000).

### Kobra: shadcn API на Base UI з MCP, Figma-кітом і звуковим шаром

- **id:** ref-cl-005
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-11-19 / 2026-11-19
- **звірено:** так
- **джерела:** [kobra.systems](https://kobra.systems/), [Pricing](https://kobra.systems/pricing)

**Правило.** Дивись на комплект: джерело з коментарями, Figma-кіт на тих самих токенах, MCP, AI-скіли для руху, звуку й міграції.

**Що подивитись.** Pricing: розділ «What you'll get» і FAQ; сторінка компонента Input OTP.

**Як це зроблено.** Tailwind і Base UI; шар синтезованих звуків, який монтують навколо застосунку. Деталей коду не вивчав; код платний.

**Доступність.** Самозвіт: WCAG 2.1 AA, перевірено скрінрідерами, RTL. Незалежно не перевірено.

**Продуктивність.** Не перевіряв.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/kobra.md (lib-kobra-000).

### Motion-Primitives: анімовані примітиви на Motion і Tailwind

- **id:** ref-cl-006
- **категорія:** натхнення
- **статус:** watch
- **додано / перевірено:** 2026-12-11 / 2026-12-11
- **звірено:** так
- **джерела:** [ibelick/motion-primitives](https://github.com/ibelick/motion-primitives) · MIT · 7 176 зірок на 2026-12-11 (`gh api`), останній push 2026-09-28, у README позначено beta · документація [motion-primitives.com/docs](https://motion-primitives.com/docs) (сам не відкривав)

**Правило.** Бери окремі техніки (morphing через спільний `layoutId`, прогресивне розмиття шарами з маскою), але додавай `prefers-reduced-motion` сам: у бібліотеці його немає.

**Що подивитись.** `components/core/`: `morphing-dialog.tsx` (картка перетікає в діалог), `progressive-blur.tsx`, `magnetic.tsx`, `sliding-number.tsx`, `text-morph.tsx`.

**Як це зроблено.** Morphing dialog: тригер і вміст ділять один `layoutId`, Motion анімує між двома розкладками; є Escape і замикання Tab між першим і останнім фокусованим елементом. Progressive blur: кілька накладених шарів з `backdrop-filter: blur()` зростаючої сили, кожен обрізаний смугою `mask-image`-градієнта — замість одного розмиття з плавним краєм. Magnetic: зсув за курсором через `useSpring`. Код не копіюємо.

**Доступність.** Перевірено сам (`gh api`, усі 33 файли `components/core/`): жоден не читає `prefers-reduced-motion` чи `useReducedMotion`. У morphing-dialog доступне імʼя тригера генерується з внутрішнього id («Open dialog …») — у своїй реалізації дай змістовний підпис. Повернення фокусу після закриття не перевіряв.

**Продуктивність.** Progressive blur — N шарів `backdrop-filter` поверх контенту: на mobile це дорогий композитинг, особливо під час скролу; тримай мало шарів і невелику площу. `layoutId`-переходи вимірюють розкладку (FLIP) — на довгих списках ризик довгих задач.

**Звʼязок із принципами.** ma-001, ma-002, ma-004, br-002, rs-003; перехресного запису в designer-man ще немає (бібліотеку бере designer-man своєю рутиною).
