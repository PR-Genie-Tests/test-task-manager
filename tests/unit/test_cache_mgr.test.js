import * as cache from '../../frontend/services/cache_mgr';

beforeEach(() => {
  localStorage.clear();
  jest.useFakeTimers();
});

afterEach(() => {
  jest.useRealTimers();
});

test('cacheSet and cacheGet work', () => {
  cache.cacheSet('key1', { x: 1 }, 1);
  expect(cache.cacheGet('key1')).toEqual({ x: 1 });

  jest.advanceTimersByTime(1500);
  expect(cache.cacheGet('key1')).toBeNull();
});

test('cacheRemove removes key', () => {
  cache.cacheSet('key2', { y: 2 }, 100);
  cache.cacheRemove('key2');
  expect(cache.cacheGet('key2')).toBeNull();
});
