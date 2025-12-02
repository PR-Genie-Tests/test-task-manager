const CACHE_PREFIX = 'tm_vm_';

export function cacheSet(key, value, ttlSeconds = 600) {
    const expires = Date.now() + ttlSeconds * 1000;
    const item = { value, expires };
    localStorage.setItem(CACHE_PREFIX + key, JSON.stringify(item));
}

export function cacheGet(key) {
    const itemStr = localStorage.getItem(CACHE_PREFIX + key);
    if (!itemStr) return null;

    try {
        const item = JSON.parse(itemStr);
        if (Date.now() > item.expires) {
            localStorage.removeItem(CACHE_PREFIX + key);
            return null;
        }
        return item.value;
    } catch {
        return null;
    }
}

export function cacheRemove(key) {
    localStorage.removeItem(CACHE_PREFIX + key);
}
