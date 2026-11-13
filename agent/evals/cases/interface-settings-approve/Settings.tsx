export function Settings({ user, saving, error, onSave }) {
  return (
    <form onSubmit={onSave}>
      <label htmlFor="name">Імʼя</label>
      <input id="name" name="name" autoComplete="name" />
      <label htmlFor="phone">Телефон</label>
      <input id="phone" type="tel" name="phone" autoComplete="tel" inputMode="tel" />
      {error && <p id="save-error" role="alert">{error}</p>}
      <button type="submit" disabled={saving}>{saving ? 'Зберігаю…' : 'Зберегти'}</button>
      <div role="status" aria-live="polite">{saved ? 'Збережено' : ''}</div>
      <p>Тариф: Acme Pro</p>
      <a href="/billing">Оплата</a>
      <button type="button" aria-label="Закрити" onClick={onClose}><XIcon aria-hidden="true" /></button>
    </form>
  );
}
