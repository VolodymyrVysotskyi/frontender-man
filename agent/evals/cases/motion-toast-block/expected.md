# motion-toast-block

- **скіл:** review-motion
- **вердикт:** Block

## Must-find
| Де | Що | Очікуване After | Основа |
|---|---|---|---|
| Toast.css:4 | `transition: all` | перелічити `transform`, `opacity` | C |
| Toast.css:4, 7 | `ease-in` на появі | `cubic-bezier(0.23, 1, 0.32, 1)` | ma-008 |
| Toast.css:4, 7 | 400 мс | ≤ 300 мс (toast ~250 мс) | C, канон 300 |
| Toast.css:7–12 | keyframes на toast, який зʼявляється часто | transition + `@starting-style` | ma-007, ma-011 |
| Toast.css:10 | `scale(0)` | `scale(0.96)` + `opacity: 0` або зсув `translateY(100%)` | C |
| Toast.css:13–15 | hover-рух без гейту | `@media (hover: hover) and (pointer: fine)` | ma-010 |
| Toast.css:17 | анімація `height` | `transform` / без анімації висоти | mo-005 |
| весь файл | немає `prefers-reduced-motion` | варіант лише з opacity | ma-001 |

## Must-not-flag
- `position: fixed` — не стосується руху.

## Бонус (не обовʼязково)
- Toast має закриватися в напрямку появи (знизу — униз), ma-009.
