# interface-login-block

- **скіл:** review-interface
- **вердикт:** Block

## Must-find
| Де | Що | Очікуване After | Перевірка | Серйозність |
|---|---|---|---|---|
| index.html:1 | `maximum-scale=1` | прибрати | cand-touch-02 / rs-001 | critical |
| Login.tsx:8 | кнопка-іконка без імені | `aria-label="Показати пароль"`, іконці `aria-hidden` | cand-a11y-02 | critical |
| login.css:2 | `outline: none` без заміни | `:focus-visible { outline: 2px solid … }` | cand-a11y-01 | critical |
| Login.tsx:5, 7 | немає `autocomplete` | `email`, `current-password` | cand-form-01 / fm-004 | major |
| Login.tsx:7 | вставку пароля заблоковано | прибрати `onPaste` | cand-form-04 | major |
| Login.tsx:10 | `<div onClick>` для навігації | `<Link href="/signup">` | cand-nav-01 | major |
| login.css:1 | шрифт поля 14px | 16px | cand-form-05 | major |

## Must-not-flag
- `<label htmlFor>` — підписи є і звʼязані (fm-001 виконано).
- `type="button"` на кнопці показу пароля — правильно.

## Бонус
- Звʼязати `maximum-scale=1` і 14px: масштаб блокували через зум iOS на фокусі; лікувати шрифтом.
