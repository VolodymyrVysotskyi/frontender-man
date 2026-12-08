# Джерела

| Джерело | Тип | Довіра | Що беремо |
|---|---|---|---|
| MDN Web Docs (developer.mozilla.org) | документація | B | CSS, HTML, JS, Web API, compat |
| WHATWG HTML Standard (html.spec.whatwg.org) | стандарт | B | event loop, форми, поведінка браузера |
| W3C CSS Working Drafts (w3.org/TR) | стандарт | B | каскад, шари, layout |
| ECMAScript (tc39.es/ecma262) | стандарт | B | мова JavaScript |
| W3C WAI — WCAG 2.2 (w3.org/WAI/WCAG22) | стандарт | B | форми, цілі дотику, reflow, зміна тексту |
| OWASP Cheat Sheet Series (cheatsheetseries.owasp.org) | практика безпеки | B | XSS, CSP, зберігання токенів |
| GOV.UK Design System (design-system.service.gov.uk) | гайдлайн + ресерч | B | помилки у формах, підсумок помилок |
| Web Almanac / HTTP Archive (almanac.httparchive.org) | великі дані | A | поширеність практик у вебі (лише як підтвердження) |
| web.dev (Google) | статті | C/B | продуктивність (Core Web Vitals), перевірити кожну статтю окремо |
| Awwwards (awwwards.com) та подібні вітрини нагород | галерея сайтів | натхнення (без рівня) | референси: анімації, переходи, композиція. Не доказ; код не копіюємо |
| GitHub-репозиторії (github.com): open-source UI-бібліотеки, дизайн-системи, awesome-списки, демо анімацій | код і документація | натхнення (без рівня); як доказ — лише разом з MDN/специфікацією | підходи до реалізації, структура компонентів, ефекти. Беремо підхід і посилання, код не копіюємо; ліцензію не порушуємо |
| Демо бібліотек анімації (GSAP, Motion та подібні) | документація бібліотек | натхнення (без рівня) | техніки хореографії, переходи; перевіряти вплив на продуктивність і `prefers-reduced-motion` |
| emilkowalski/skills (github.com/emilkowalski/skills) | скіли для агентів, MIT, © 2026 Emil Kowalski | C | рух і реалізація: криві, тривалості, пружини, жести, хореографія, продуктивність анімацій, mobile-native. Автор — Linear, Vercel, Sonner, Vaul. Практика одного автора: у principles лише після підтвердження HIG/Material/MDN/WCAG. Адаптуємо з атрибуцією MIT. Дайджест стежить за комітами (останній імпорт — f7ce8c0, 2026-11-12) |
| Vercel Web Interface Guidelines (github.com/vercel-labs/web-interface-guidelines) | гайдлайн реалізації, MIT | C | форми, навігація, touch, доступність, контент, продуктивність. Основа скіла review-interface і knowledge/checks/candidates.md. У principles — лише після підтвердження MDN/WCAG. Дайджест стежить за змінами AGENTS.md |
| vercel-labs/agent-skills (github.com/vercel-labs/agent-skills) | скіли для агентів, MIT | C | react-view-transitions (доповнення ma-002), react-best-practices |
| mblode/agent-skills (github.com/mblode/agent-skills) | скіли для агентів, MIT, © 2026 Matthew Blode | C | ui-animation: правила руху, криві; скрипти зняття кривої з відео (agent/tools/motion-capture) |
| MengTo/Skills (github.com/MengTo/Skills) | скіли веб-дизайну, MIT, © 2026 Meng To | натхнення (без рівня) | техніки для references/ (WebGL, scroll reveal, blur); фільтр стилю власника обовʼязковий, більшість скілів строкаті |
| Rauno Freiberg — interfaces (github.com/raunofreiberg/interfaces) | гайдлайн, 2023, файлу ліцензії немає | C | першоджерело Vercel guidelines; лише посилання, без перекладу |
| aiforui.dev/skills | сайт-вітрина тих самих скілів | C | анонси нових скілів і змін; первинне джерело — репозиторій |
| Apple Human Interface Guidelines (developer.apple.com/design/human-interface-guidelines) | гайдлайн платформи | B | рух, жести, доступність руху. Сторінки рендеряться JS: відкривати у вбудованому браузері |
| Material Design 3 (m3.material.io) | дизайн-система Google | B | easing і тривалості переходів, motion. Сторінки рендеряться JS: відкривати у вбудованому браузері |
| TanStack Query (tanstack.com/query) | документація бібліотеки | B | стан, кеш, серверні дані |
| Codrops (tympanus.net/codrops) | туторіали, демо, кейси, добірка сайтів | натхнення (без рівня) | реалізація ефектів (GSAP, WebGL, шейдери, CSS), розбір кейсів. Дизайнерську частину (кейси, інтервʼю) бере designer-man. Автозавантаження дає 403, відкривати у вбудованому браузері; код не копіюємо, перевіряти ліцензію демо |
| Chrome for Developers blog (developer.chrome.com/blog), Modern Web Guidance (github.com/GoogleChrome/modern-web-guidance) | блог вендора, скіли для агентів, Apache-2.0 | C/B | перелік типових помилок реалізації (Top 10 things AI gets wrong) — кандидати у `checks/candidates.md`; кожен пункт перевіряти за MDN/WCAG. Eval-цифри — вендора про власний продукт, не доказ |
| WebKit blog (webkit.org/blog) | блог рушія | B | Safari/WebKit features, поради авторів стандартів (Jen Simmons та ін.); першоджерело для поведінки Safari. Кінець релізних нотаток часто не читаємо повністю |
| The Component Gallery (component.gallery) | довідник компонентів: 60 компонентів, 95 дизайн-систем | натхнення / довідник; статті — C | приклади розмітки й ARIA для 12 компонентів зі статтями (Accordion, Tabs, Popover, Tree view…). Помилки трапляються (Tabs: переплутані стрілки; Popover: застаріле «Popover API експериментальний») — звіряти з ARIA APG і MDN. Повний розбір — designer-man/knowledge/patterns/ |
| Curations Supply (curations.supply) | каталог каталогів, 287 добірок; тег Development — 24 | мета-джерело (без рівня) | де шукати нові бібліотеки компонентів (React Bits, Magic UI, Fancy, 21st.dev…). Список вантажиться з API `supacache.pandanetwork.workers.dev`. Розбір 2026-12-08: knowledge/references/component-libraries.md ref-cl-008…012 |

Додавати нові джерела з поясненням, чому їм довіряємо. Джерела, які тільки описують власний продукт, не беремо як доказ.
