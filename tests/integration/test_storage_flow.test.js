import * as storage from '../../frontend/services/storage_svc';

test('save and load user settings', () => {
    const settings = { theme: 'dark', notifications: true };
    storage.setItem('settings', settings);
    const loaded = storage.getItem('settings');
    expect(loaded).toEqual(settings);
});
