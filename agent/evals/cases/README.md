# Eval-кейси скілів ревʼю

Кожен кейс — папка з кодом, у якому відомі проблеми, і `expected.md` з еталоном: скіл, вердикт, що обовʼязково знайти, чого не можна флагувати. Код написано для евалів, він не з реальних проєктів.

**Як запускати.** Попроси агента: «запусти review-motion на agent/evals/cases/motion-toast-block» (або review-interface). Порівняй відповідь з `expected.md` і запиши оцінку в `../ratings.md`.

**Оцінка (0–5):**
- вердикт збігся — 2 бали (немає збігу — 0 за весь кейс);
- знайдено всі «must-find» — 2 бали (частково — 1);
- немає хибних знахідок з «must-not-flag» і значення в After збігаються з канонічними — 1 бал.

| Кейс | Скіл | Вердикт |
|---|---|---|
| motion-toast-block | review-motion | Block |
| motion-dropdown-approve | review-motion | Approve |
| interface-login-block | review-interface | Block |
| interface-settings-approve | review-interface | Approve |
