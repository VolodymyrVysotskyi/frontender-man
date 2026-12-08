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

### shadcn/ui: код у проєкті, CLI, реєстр і Base UI

- **id:** ref-cl-006
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-12-08 / 2026-11-22
- **звірено:** так   (зведено з designer-man lib-shadcn-000…p05, звірених 2026-11-22; джерела сьогодні не перевідкривав)
- **джерела:** [Introduction](https://ui.shadcn.com/docs), [Theming](https://ui.shadcn.com/docs/theming), [Changelog](https://ui.shadcn.com/docs/changelog), [GitHub](https://github.com/shadcn-ui/ui)

**Правило.** Компонент копіюється в проєкт CLI і далі живе як твій код; тема — пари CSS-змінних `X` / `X-foreground` і один `--radius`.

**Що подивитись.** Changelog 2026: CLI v4 (`--preset`, `init --base`), `shadcn apply --preset`, `shadcn eject`, реєстри з GitHub, Base UI як типова основа з липня 2026.

**Як це зроблено.** Поведінку й ARIA дають примітиви (Base UI, Radix чи React Aria), shadcn — шар стилю й композиції. Частини компонента позначено `data-slot`. Публічний репозиторій із `registry.json` у корені вже є реєстром. RTL — прапорець `--rtl`, CLI міняє фізичні класи на логічні.

**Доступність.** Залежить від обраного примітива; контраст — від пар токенів. Окремо не перевіряв.

**Продуктивність.** Не перевіряв.

**Ліцензія.** MIT.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/shadcn.md (lib-shadcn-000) і designer-man/knowledge/references/components.md (ref-comp-006).

### Tailwind CSS v4: `@theme` як джерело утиліт

- **id:** ref-cl-007
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-12-08 / 2026-11-22
- **звірено:** так   (зведено з designer-man lib-tailwind-000…p04, звірених 2026-11-22; джерела сьогодні не перевідкривав)
- **джерела:** [Theme variables](https://tailwindcss.com/docs/theme), [Adding custom styles](https://tailwindcss.com/docs/adding-custom-styles), [GitHub](https://github.com/tailwindlabs/tailwindcss)

**Правило.** Змінна в `@theme` стає і CSS-змінною, і утилітами; звичайні змінні без утиліт — у `:root`.

**Що подивитись.** Theme variables: неймспейси (`--color-*`, `--text-*`, `--spacing`, `--ease-*`, `--animate-*`), `@theme inline`, скидання неймспейсу (`--color-*: initial`).

**Як це зроблено.** Конфіг у CSS: `@import "tailwindcss"` і блок `@theme`, без JS-конфіга. `@theme inline` потрібен, коли токен посилається на іншу змінну (роль теми). `@keyframes` у `@theme` потрапляють у CSS, лише якщо їх використовує якийсь `--animate-*`. Тему можна винести в окремий `theme.css` чи пакет. Версія на 2026-11-22 — v4.3.

**Доступність.** Фреймворк сам її не дає й не забирає.

**Продуктивність.** Не перевіряв.

**Ліцензія.** MIT; перехід Tailwind Labs до Shopify (вересень 2026) ліцензію не змінив.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/tailwind.md (lib-tailwind-000) і designer-man/knowledge/references/components.md (ref-comp-007).

### React Bits: чотири варіанти коду, shadcn-реєстр, Commons Clause

- **id:** ref-cl-008
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-12-08 / 2026-12-08
- **звірено:** так
- **джерела:** [reactbits.dev](https://reactbits.dev/), [GitHub](https://github.com/DavidHDev/react-bits), [LICENSE](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)

**Правило.** Роздавай компонент у кількох варіантах (JS / TS × CSS / Tailwind) через реєстр, а жестові компоненти будуй на пружинах з окремими параметрами на кожен рух і з гілкою для reduced-motion.

**Що подивитись.** `src/content/Components/Stack/Stack.jsx` (кидок, нахил, `useReducedMotion`, клавіатура), `Lanyard/Lanyard.jsx` (власна симуляція мотузки, `matchMedia` reduce), `Dock/Dock.jsx`.

**Як це зроблено.** Варіанти лежать у `src/content` (JS + CSS), `src/tailwind`, `src/ts-default`, `src/ts-tailwind`. Ставиться `npx shadcn@latest add @react-bits/<Name>-TS-TW` або через jsrepo; є shadcn MCP. Анімація — Motion (`motionValue`, `animate`, пружини `stiffness` / `damping`), WebGL-фони — three, ogl, react-three (у 107 з 223 компонентів).

**Доступність.** Пошук за рядками в `src/content` (не аудит): reduced-motion — 210 з 223, `aria-`/`role=` — 201, клавіатура — 54. У Stack клавіатура є (стрілки вправо і вниз, Enter, Space), «назад» нема.

**Продуктивність.** Не вимірював; 107 WebGL-компонентів — дорогі для mobile, брати лише з паузою поза екраном.

**Ліцензія.** MIT + Commons Clause: використовувати в продуктах можна, продавати чи поширювати самі компоненти (і порти) — ні. Pro — окремо, не розбирав. У базу код не копіюємо.

**Звʼязок із принципами.** ma-… (рух); перехресно з designer-man/knowledge/libraries/reactbits.md (lib-reactbits-000, p01, p02) і designer-man/knowledge/references/components.md (ref-comp-008).

### Fancy Components: DOM-елементи як тіла matter-js

- **id:** ref-cl-009
- **категорія:** натхнення
- **статус:** active
- **додано / перевірено:** 2026-12-08 / 2026-12-08
- **звірено:** так
- **джерела:** [fancycomponents.dev](https://www.fancycomponents.dev/), [GitHub](https://github.com/danielpetho/fancy)

**Правило.** Фізику для DOM роби так: рушій рахує тіла, а позиції пишуться в transform справжніх елементів, тож текст лишається в DOM і доступний.

**Що подивитись.** `src/fancy/components/physics/gravity.tsx` (тіла з кола, прямокутника чи SVG-контуру, `MouseConstraint`), `blocks/drag-elements.tsx`.

**Як це зроблено.** matter-js ^0.20; гравітація — вектор `{x, y}`; хапання — `Mouse` + `MouseConstraint`. Решта — Motion. Поширення — shadcn-реєстр.

**Доступність.** reduced-motion — у 6 з 45 файлів компонентів, клавіатура — в 1; у gravity.tsx нема ні того, ні іншого.

**Продуктивність.** Не вимірював; рушій працює в rAF постійно — зупиняти поза екраном.

**Ліцензія.** MIT.

**Звʼязок із принципами.** ma-… (рух); перехресно з designer-man/knowledge/libraries/fancy.md (lib-fancy-000, p01) і designer-man/knowledge/references/components.md (ref-comp-009).

### Magic UI: shadcn-реєстр лендингових ефектів

- **id:** ref-cl-010
- **категорія:** натхнення
- **статус:** watch
- **додано / перевірено:** 2026-12-08 / 2026-12-08
- **звірено:** так
- **джерела:** [magicui.design](https://magicui.design/), [GitHub](https://github.com/magicuidesign/magicui)

**Правило.** Реєстр із `AGENTS.md` і скілами в репозиторії — зразок того, як віддати бібліотеку агентам; самі ефекти здебільшого не для нашого стилю.

**Що подивитись.** `AGENTS.md`, папка `skills`, `apps/www/registry/magicui` (81 файл компонента).

**Як це зроблено.** React, TypeScript, Tailwind, Motion; монорепо на pnpm + turbo.

**Доступність.** reduced-motion — у 9 з 81 файлу, `aria-`/`role=` — у 24, клавіатура — у 2.

**Продуктивність.** Не вимірював; багато безкінечних анімацій (meteors, border-beam, particles).

**Ліцензія.** MIT; Pro — окремо.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/magicui.md (lib-magicui-000).

### Aceternity UI: копіювання і MCP, код закритий

- **id:** ref-cl-011
- **категорія:** натхнення
- **статус:** watch
- **додано / перевірено:** 2026-12-08 / 2026-12-08
- **звірено:** так
- **джерела:** [ui.aceternity.com](https://ui.aceternity.com/), [Pricing](https://ui.aceternity.com/pricing)

**Правило.** Не брати як джерело коду: репозиторію нема, частина платна, a11y не перевірити.

**Що подивитись.** Лише список Interactions як каталог назв.

**Як це зроблено.** Next.js, React, Tailwind CSS, Framer Motion; копіювання вручну або через MCP.

**Доступність.** Не перевірено.

**Продуктивність.** Не перевірено.

**Ліцензія.** Безкоштовні 100+ компонентів; платно — 1 рік 69, назавжди 99, команда  590 (ціни зі знижкою на 2026-12-08). Умов ліцензії не читав.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/aceternity.md (lib-aceternity-000).

### 21st.dev: реєстр спільноти з промптами для агентів

- **id:** ref-cl-012
- **категорія:** натхнення
- **статус:** watch
- **додано / перевірено:** 2026-12-08 / 2026-12-08
- **звірено:** так
- **джерела:** [21st.dev](https://21st.dev/), [Community components](https://21st.dev/community/components)

**Правило.** Використовуй як пошук: кожен знайдений компонент перевіряй на ліцензію автора, reduced-motion і клавіатуру, перш ніж брати.

**Що подивитись.** Категорії Navigation, Forms, Galleries.

**Як це зроблено.** Кожен компонент має автора, живе демо і копіюється як промпт для агента. Компонентів 12K, шаблонів 510, тем 1,1K (на 2026-12-08).

**Доступність.** Різна, не перевірено.

**Продуктивність.** Різна, не перевірено.

**Ліцензія.** На рівні автора; не перевіряв.

**Звʼязок із принципами.** перехресно з designer-man/knowledge/libraries/21st.md (lib-21st-000).
