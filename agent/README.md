# Агент (фаза 2)

Тут житиме сам Frontender Man:
- `SYSTEM.md` — хто він, як мислить, як відповідає (ще не написано)
- `skills/` — окремі вміння (генерація компонентів — перший скіл)
- `evals/` — кейси з еталонними відповідями, щоб міряти, чи агент кращий за базову модель (`evals/cases/`: 4 кейси для скілів ревʼю)
- `tools/` — допоміжні інструменти (`motion-capture/`: крива руху з відео, адаптовано з mblode/agent-skills, MIT)

Принцип: агент не «знає все», а спирається на `knowledge/principles` і цитує id практик у своїх порадах (наприклад, `rs-003` для цілей дотику).

## Скіли

| Скіл | Що робить | Статус |
|---|---|---|
| генерація компонентів | Компонент з макета або опису: семантичний HTML, адаптивний CSS, стани (завантаження, помилка, порожньо), доступність | не створено |
| [review-motion](skills/review-motion/SKILL.md) | Ревʼю руху: таблиця Before \| After \| Why з file:line, вердикт Approve/Block. Стандарти — `STANDARDS.md`, статичні підказки — `scan.sh`. Адаптовано з emilkowalski/skills (MIT) | створено 2026-11-13, гібрид B/C і канонічні значення — 2026-11-13 |
| [review-interface](skills/review-interface/SKILL.md) | Ревʼю реалізації інтерфейсу (форми, навігація, touch, a11y, стани, контент). Чекліст — `knowledge/checks/candidates.md`, B — з principles за id, C — `STANDARDS.md`, підказки — `scan.sh`. На основі Vercel Web Interface Guidelines (MIT) | створено 2026-11-13 |

`.claude/skills` — посилання на `agent/skills`, тому скіли доступні Claude Code напряму.
