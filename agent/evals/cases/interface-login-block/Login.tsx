export function Login({ onSubmit, router }) {
  return (
    <form onSubmit={onSubmit}>
      <label htmlFor="email">Email</label>
      <input id="email" type="email" name="email" />
      <label htmlFor="password">Пароль</label>
      <input id="password" type="password" name="password" onPaste={(e) => e.preventDefault()} />
      <button type="button" onClick={() => setShow(!show)}><EyeIcon /></button>
      <button type="submit">Увійти</button>
      <div onClick={() => router.push('/signup')}>Створити акаунт</div>
    </form>
  );
}
