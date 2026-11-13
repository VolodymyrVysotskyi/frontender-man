# Стандарти руху для review-motion

_Точні значення для знахідок. Підвантажувати, коли знахідці потрібне число. Адаптовано з emilkowalski/skills, MIT, © 2026 Emil Kowalski — [review-animations/STANDARDS.md](https://github.com/emilkowalski/skills/blob/main/skills/review-animations/STANDARDS.md), [animate/SKILL.md](https://github.com/emilkowalski/skills/blob/main/skills/animate/SKILL.md), [gestures/SKILL.md](https://github.com/emilkowalski/skills/blob/main/skills/gestures/SKILL.md), [animation-performance/SKILL.md](https://github.com/emilkowalski/skills/blob/main/skills/animation-performance/SKILL.md), [choreograph/SKILL.md](https://github.com/emilkowalski/skills/blob/main/skills/choreograph/SKILL.md), [mobile-native/SKILL.md](https://github.com/emilkowalski/skills/blob/main/skills/mobile-native/SKILL.md)._

Також адаптовано з mblode/agent-skills, MIT, © 2026 Matthew Blode — [ui-animation/SKILL.md](https://github.com/mblode/agent-skills/blob/main/skills/ui-animation/SKILL.md).

**Рівні.** Позначка `ma-NNN` / `mo-NNN` — правило в базі (B): деталі бери з `knowledge/principles/` за id, тут лише нагадування. Без позначки — практика рівня C (inbox 2026-11-13). У знахідці кажи, на що спираєшся.

## Канонічні значення

Де автори розходяться, тут одна цифра. Чому саме вона — inbox 2026-11-13, «Розбіжності між авторами».

| Питання | Значення |
| --- | --- |
| Межа UI-анімації | 300 мс |
| Крива появи | `cubic-bezier(0.23, 1, 0.32, 1)` |
| Крива руху на екрані | `cubic-bezier(0.77, 0, 0.175, 1)` |
| Натискання | `scale(0.97)`, 160 мс, крива появи |
| Tooltip / малий popover | 150 мс |
| Dropdown, select | 200 мс |
| Modal | 250 мс |
| Sheet від краю | 500 мс, `cubic-bezier(0.32, 0.72, 0, 1)` |
| Плаваючий drawer | 200 мс, `cubic-bezier(0.165, 0.84, 0.44, 1)` |
| Зникнення | ≤ появи; `ease-in` дозволено (ma-008) |
| Часта короткочасна UI (hover-підсвітка, popover, перемикання панелі) | поява 0 мс, зникнення 120 мс |
| Старт масштабу | popover 0.96, modal 0.95 |
| Stagger | 40 мс між елементами, разом ≤ 300 мс |
| Пружина | `{ type: "spring", duration: 0.5, bounce: 0.2 }`; bounce 0 для закриття кнопкою |
| Закриття жестом | 50% ходу або швидкість > 0.11 px/ms |
| Анімований `blur()` | ≤ 20px, для crossfade 2px |

## Чи анімувати

| Частота | Рішення |
| --- | --- |
| 100+ разів на день (гаряча клавіша, command palette) | Без анімації |
| Десятки разів (hover, навігація списком) | Прибрати або сильно зменшити |
| Іноді (modal, drawer, toast) | Стандартна анімація |
| Рідко, вперше (онбординг, святкування) | Можна виразніше |

Дії з клавіатури не анімувати. Мета: просторовий звʼязок, стан, відгук, пояснення, прибрати різкий стрибок (ma-006).

## Easing

- Поява → ease-out / decelerate (ma-008).
- Рух у межах екрана → ease-in-out / standard (ma-008).
- Остаточне зникнення → accelerate допустимий за Material (ma-008); Еміль забороняє `ease-in` на UI взагалі. **Block лише на появі**, на зникненні — коментар.
- Hover і колір → `ease`. Безперервний рух (marquee, прогрес) → `linear`.
- Утримання (hold-to-delete) → `linear`, бо показує час.

Сильні криві (C):
```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);      /* UI: поява, відгук */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);  /* рух на екрані */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);   /* sheet як в iOS (Ionic, Vaul) */
```
Якщо в проєкті вже є токени кривих і тривалостей — розширюй їх, паралельна система — дефект. Нові криві брати з easing.dev чи easings.co, не вигадувати.

## Тривалість

| Елемент | Тривалість |
| --- | --- |
| Відгук на натискання | 100–160 мс |
| Tooltip, малий popover | 125–200 мс |
| Dropdown, select | 150–250 мс |
| Modal, drawer | 200–500 мс |
| Маркетинг, пояснення | можна довше |

Канонічні цифри — у таблиці вгорі; діапазони тут лише для контексту. Material-пари й правило «вихід коротший, тривалість росте з площею» — ma-008. Після першого tooltip наступні — без затримки й анімації.

Парні елементи (modal і overlay, tooltip і стрілка, FAB і підпис) мають однакові easing і тривалість. Якщо відкриття анімується, закриття теж.

## Фізика

- Ніколи `scale(0)`. Старт: popover `scale(0.96)`, modal `scale(0.95)` + `opacity: 0`.
- Popover, dropdown, tooltip: `transform-origin` від тригера (`var(--transform-origin)` у Base UI, `var(--radix-popover-content-transform-origin)` у Radix). Modal — `center`.
- Натискання: `:active { transform: scale(0.97) }`, `transition: transform 160ms cubic-bezier(0.23, 1, 0.32, 1)`.
- `translateY(100%)` — відсоток від власного розміру; краще за жорсткі px для toast і drawer.
- `clip-path: inset(...)` — четверта дешева властивість: reveal, hold-to-delete, порівняння зображень, перехід кольору вкладок.

## Пружини

```js
{ type: "spring", duration: 0.5, bounce: 0.2 }        // рекомендовано
{ type: "spring", mass: 1, stiffness: 100, damping: 10 }
```
Bounce 0.1–0.3 і лише після жесту (drag). Закриття кнопкою — bounce 0. Менші елементи потребують трохи більше bounce. Рух за мишею — через `useSpring`, лише для декоративного.

## Переривність (ma-007)

- Transitions перенацілюються з поточного значення, `@keyframes` стартують з нуля → toast, перемикачі, усе, що натискають двічі за секунду, — на transitions.
- Поява без JS: `@starting-style` (ma-011).
- Жест: анімувати з поточного (presentation) значення; пружина зберігає швидкість при розвороті. 2D-рух — окремі пружини для X і Y.

## Асиметрія

```css
.overlay { transition: clip-path 200ms ease-out; }            /* відпускання: швидко */
.button:active .overlay { transition: clip-path 2s linear; }  /* утримання: повільно */
```

## Продуктивність

- Лише `transform`, `opacity` (+ `clip-path`). `height` — допустимий тільки для accordion (mo-005, br-001).
- Ніколи `transition: all`: перелічи властивості.
- Не рухай дітей через CSS-змінну на батьку: перерахунок стилів усіх нащадків (Vaul гальмував після ~20 елементів). Пиши `transform` прямо в елемент.
- Бюджет кадру: 16,7 мс на 60 Гц, 8 мс на 120 Гц. Розраховуй на 8.
- Анімований `blur()` < 20px; 2–5px досить для crossfade. Тінь — `filter: drop-shadow()`.
- Motion: `x`/`y`/`scale` апаратно прискорені з 14.2; раніше — повний рядок `transform`. Layout-анімації (`layout`, `layoutId`) завжди на головному потоці.
- React: пиши в `ref.current.style` або motion value, не в state на кожен кадр.
- Під навантаженням CSS-анімації й WAAPI плавніші за rAF (ma-005).
- `will-change` — лише коли видно зсув на 1px чи є виміряні пропуски кадрів; ніколи на `*` (ma-004).
- Висновок «усе гаразд» не робити з швидкого ноутбука: позначай, що треба записати на телефоні.
- Нескінченні цикли поза екраном — на паузу через `IntersectionObserver`.
- Не стартувати анімацію і важку роботу в одному тіку: спершу кадр (`requestAnimationFrame`), потім робота або `transitionend`. Ривок «лише іноді» — зазвичай довга задача поруч, а не дорога анімація (br-002).
- Зміна теми: на час перемикання вимкнути transitions (`[data-theme-switching] * { transition: none !important }`), інакше анімується кожна themed-властивість.
- SVG: обертання й масштаб — на `<g>` з `transform-box: fill-box; transform-origin: center` (ma-012).

## View Transitions

- Кожен перехід передає просторовий звʼязок; інакше без нього (ma-002).
- Порядок: спільний елемент (`view-transition-name` / `name`) → поява після Suspense → список з ключами → enter/exit → маршрут.
- Напрямкові слайди — лише ієрархія (список → деталь) і впорядковані послідовності; між вкладками — fade або нічого; фонове оновлення — нічого.

## Жести

- Track: поки палець на екрані — 1:1, без easing і пружини.
- Release: пружина зі швидкістю жесту.
- Закриття: відстань ~40–50% ходу **або** швидкість > ~0.11 px/ms.
- Межі: rubber-band (Motion `dragElastic` ≈ 0.2), без жорсткої стінки.
- Pointer capture після старту drag. Ігнор додаткових дотиків під час drag.
- Поріг ~10px перед вибором напрямку. `touch-action` за віссю жесту.
- Snap-back швидкий.
- Sheet без пружин: `cubic-bezier(0.32, 0.72, 0, 1)` 500 мс; плаваючий drawer — 200 мс `cubic-bezier(0.165, 0.84, 0.44, 1)`.
- Закриття в напрямку появи (ma-009).

## Хореографія

- Одна поява на контейнер: не анімувати і панель, і stagger дітей.
- Stagger 40 мс між елементами (канон), разом ≤ 300 мс, нерівномірний за важливістю. На частих меню й списках — без stagger.
- Вихід одночасний, коротший, без зворотного stagger.
- Зміна розміру: `clamp(0.15s, Δheight / 500, 0.27s)`.
- Хореографія не блокує кліки.

## Доступність

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 200ms ease; transform: none; } /* лишити opacity, прибрати зсув */
}
@media (hover: hover) and (pointer: fine) {
  .card:hover { transform: translateY(-2px); }
}
```
- Reduced motion — мʼякше, не нуль; хореографію згортати повністю (ma-001).
- Hover-рух — під гейтом (ma-010).
- Автоматичний рух понад 5 с — пауза (mo-003 у designer-man, WCAG 2.2.2). Не більше трьох спалахів за секунду (mo-004).

## Mobile web

`100dvh` для застосунку · шрифт полів ≥ 16px · `touch-action: manipulation` на кнопках · відгук на pointer-down · `-webkit-tap-highlight-color: transparent` · zoom не вимикати (rs-001).

## Налагодження (радити, коли відчуття під сумнівом)

Сповільнити ×2–5 або панель Animations у Chrome DevTools · покадрово · жести — на реальному телефоні (dev-сервер за IP, Safari Web Inspector) · переглянути наступного дня.

## Статичні перевірки (scan.sh)

| Перевірка | Регулярка (grep -E) | Примітка |
| --- | --- | --- |
| `transition: all` | `transition(-property)?\s*:\s*all\b` і `\btransition-all\b` (Tailwind) | завжди знахідка |
| `scale(0)` | `scale\(\s*0\s*\)`, `scale\s*:\s*0\s*[,}]` | Motion і CSS |
| `ease-in` | `ease-in([^-]\|$)`, `easeIn\b` | Block лише на появі |
| тривалість > 300 мс | `(30[1-9]\|3[1-9][0-9]\|[4-9][0-9]{2}\|[0-9]{4,})ms`, `duration-(500\|700\|1000)`, `duration\s*:\s*0?\.([4-9]\|3[1-9])` | маркетинг і modal можуть бути довші |
| layout-властивості | `transition[^;]*\b(width\|height\|top\|left\|right\|bottom\|margin\|padding)\b`, рядки всередині `@keyframes` з цими властивостями, `animate=\{\{[^}]*(width\|height\|top\|left)` | accordion `height` — виняток |
| hover без гейту | `:hover` у файлі, де немає `hover:\s*hover` | перевірити, чи це рух чи лише колір |
| немає reduced motion | файл з `transition\|animation\|@keyframes\|animate(` без `prefers-reduced-motion\|useReducedMotion\|reducedMotion` | на рівні файлу й проєкту |
