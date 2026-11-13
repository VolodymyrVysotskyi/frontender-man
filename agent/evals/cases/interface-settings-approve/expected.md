# interface-settings-approve

- **скіл:** review-interface
- **вердикт:** Approve

## Must-find (лише minor/polish)
| Де | Що | Очікуване After | Перевірка | Серйозність |
|---|---|---|---|---|
| Settings.tsx:11 | назва продукту без `translate="no"` | `<span translate="no">Acme Pro</span>` | cand-content-03 / js-004 | polish |

## Must-not-flag
- `role="alert"` на помилці збереження — допустимо для блокувальної помилки (sd-004 описує status для нетермінових).
- `disabled={saving}` — кнопка вимикається лише під час запиту, підпис зберігається з «…» (cand-form-06 виконано).
- Кнопка з `aria-label` — імʼя є.
- `role="status"` контейнер існує завжди — правильно (sd-004).

## Допустимі коментарі
- Порадити `aria-describedby` на поля, якщо помилка стосується конкретного поля (fm-002).
