# frontend-security

_Курована база. Формат — templates/principle.md. Лише рівні A і B._

### Екранувати за замовчуванням: textContent, а не innerHTML

- **id:** sec-001
- **рівень:** B
- **статус:** active
- **додано / перевірено:** 2026-11-10 / 2026-12-13
- **звірено:** так
- **джерела:** [OWASP — Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [OWASP — DOM based XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)

**Правило.** Текст від користувача або з API вставляй через `textContent` або фреймворкову екранізацію; `innerHTML`, `dangerouslySetInnerHTML` і `eval` використовуй лише з перевіреним санітизованим вмістом.

**Чому.** Вставлений HTML з недовіреного джерела виконує скрипти в контексті сайту (XSS): вони читають сесію, змінюють сторінку, відправляють дані.

**Коли не застосовувати.** Вставка статичної розмітки, яку автор проєкту написав сам, не є XSS-ризиком. Якщо потрібен багатий текст від користувача, використовуй перевірений санітизатор.

**Платформи.** Web і mobile web однаково. У WebView мобільних застосунків ризик вищий, якщо дозволено виконання довільного JS.

**Як перевірити.** Введення `<img src=x onerror=alert(1)>` у будь-яке текстове поле відображається як текст, а не виконується.

### Політика CSP обмежує джерела скриптів

- **id:** sec-002
- **рівень:** B
- **статус:** active
- **додано / перевірено:** 2026-11-10 / 2026-12-13
- **звірено:** так
- **джерела:** [MDN — Content-Security-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy), [MDN — Content Security Policy (CSP), гайд](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), [MDN — Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API), [OWASP — Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [OWASP — Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)

**Правило.** Віддавай заголовок `Content-Security-Policy` з явним переліком джерел скриптів і стилів; уникай `unsafe-inline` і `unsafe-eval`, а інлайн-скрипти заміняй на файли або nonce.

**Доповнення (2026-11-15).** Trusted Types — Baseline Newly available з лютого 2026 (MDN): директива CSP `require-trusted-types-for 'script'` змушує передавати у DOM XSS sinks (на кшталт `innerHTML`) лише Trusted Types, інакше `TypeError`; директива `trusted-types` обмежує імена політик.

**Доповнення (2026-12-13).** OWASP: сучасна практика — «Strict CSP» на nonce або hash (за бажанням `strict-dynamic`), бо allowlist легше обійти; заголовок — бажаний спосіб (слати у всіх відповідях), `<meta http-equiv>` — запасний і без `frame-ancestors`, sandbox та звітів; `X-Frame-Options` застарів, його замінює `frame-ancestors`; `Report-Only` — для обкатки.

**Чому.** CSP не дає браузеру виконати скрипт, якого немає в політиці, навіть якщо XSS вже потрапив у сторінку. Це другий шар захисту поверх екранування.

**Коли не застосовувати.** Для локальної розробки політику можна ослабити, але продакшн-політика має бути строгою. Старі сторонні віджети можуть потребувати винятків, які треба задокументувати.

**Платформи.** Web. Мобільний web успадковує ту саму політику; не забудь перевірити вбудовані WebView.

**Як перевірити.** У консолі браузера немає порушень CSP на основних сторінках; спроба виконати інлайн-скрипт блокується і видає повідомлення про політику.

### ⚠️ Міф: «localStorage безпечний для токенів сесії»

- **id:** sec-003
- **тип:** міф
- **рівень:** B
- **статус:** active
- **додано / перевірено:** 2026-11-10 / 2026-12-20
- **звірено:** так
- **джерела:** [OWASP — HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html), [MDN — HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), [OWASP — Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

**Правило.** Не зберігай токени сесії або оновлення в `localStorage` чи `sessionStorage`; використовуй cookie з `HttpOnly`, `Secure` і `SameSite`, щоб скрипт не міг їх прочитати.

**Чому.** Будь-який скрипт на сторінці (включно зі стороннім або внесеним через XSS) може прочитати `localStorage`. Cookie з `HttpOnly` недоступні з JavaScript, тож навіть успішний XSS не віддасть токен. OWASP Session Management уточнює: `Secure` обовʼязковий; `SameSite` ставити явно (`Strict` або `Lax`, `None` лише з `Secure`), а не покладатися на дефолт браузера, і це додатковий шар, а не заміна CSRF-токена; `HttpOnly` не рятує, якщо XSS поєднано з CSRF; ID сесії перевидавати після логіну й зміни прав.

**Коли не застосовувати.** Не-чутливі налаштування інтерфейсу (тема, мова) у `localStorage` безпечні. Міф стосується лише секретів.

**Платформи.** Web. У мобільних застосунках на WebView токени треба зберігати в захищеному сховищі платформи, а не в веб-сховищі.

**Як перевірити.** В DevTools → Application немає токенів у Local Storage і Session Storage; сесійна cookie має прапорці HttpOnly і Secure та явний SameSite; після логіну значення сесійної cookie змінюється.
