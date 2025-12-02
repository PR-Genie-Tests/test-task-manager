import * as auth from '../../frontend/services/auth_svc';

beforeEach(() => {
  localStorage.clear();
});

test('login stores token', async () => {
  global.fetch = jest.fn(() =>
    Promise.resolve({ ok: true, json: () => Promise.resolve({ token: 'abc123' }) })
  );
  await auth.login('test@example.com', 'password');
  expect(localStorage.getItem('auth_token')).toBe('abc123');
});

test('logout removes token', () => {
  localStorage.setItem('auth_token', 'abc123');
  auth.logout();
  expect(localStorage.getItem('auth_token')).toBeNull();
});

test('isLoggedIn returns correct status', () => {
  localStorage.setItem('auth_token', 'abc123');
  expect(auth.isLoggedIn()).toBe(true);
  auth.logout();
  expect(auth.isLoggedIn()).toBe(false);
});
