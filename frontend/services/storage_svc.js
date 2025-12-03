export function saveToLocal(key, value) {
    localStorage.setItem(key, JSON.stringify(value));
}

export function loadFromLocal(key) {
    const value = localStorage.getItem(key);
    try {
        return value ? JSON.parse(value) : null;
    } catch {
        return null;
    }
}

export function removeFromLocal(key) {
    localStorage.removeItem(key);
}
