import { validateEmail, validatePassword, validateTaskName } from '../../frontend/utils/validator';

test('validateEmail accepts correct emails', () => {
  expect(validateEmail('test@example.com')).toBe(true);
  expect(validateEmail('bad-email')).toBe(false);
  expect(validateEmail('')).toBe(false);
});

test('validatePassword enforces minimum length', () => {
  expect(validatePassword('123456')).toBe(true);
  expect(validatePassword('123')).toBe(false);
});

test('validateTaskName length checks', () => {
  expect(validateTaskName('Task 1')).toBe(true);
  expect(validateTaskName('')).toBe(false);
  expect(validateTaskName('ab')).toBe(false);
});
