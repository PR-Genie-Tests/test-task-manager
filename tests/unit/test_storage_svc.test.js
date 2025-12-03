import * as storage from '../../frontend/services/storage_svc';

beforeEach(() => {
  localStorage.clear();
});

test('setItem and getItem work correctly', () => {
  storage.setItem('testKey', { a: 1 });
  const result = storage.getItem('testKey');
  expect(result).toEqual({ a: 1 });
});

test('removeItem removes stored key', () => {
  storage.setItem('testKey', { a: 1 });
  storage.removeItem('testKey');
  expect(storage.getItem('testKey')).toBeNull();
});
