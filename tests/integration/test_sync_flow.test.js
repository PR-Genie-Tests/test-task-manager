import { startTaskSync, stopTaskSync } from '../../frontend/services/sync_svc';

jest.useFakeTimers();

test('task sync starts and stops correctly', () => {
    const syncId = startTaskSync();
    expect(typeof syncId).toBe('number');

    jest.advanceTimersByTime(300000); // advance 5 minutes
    stopTaskSync(syncId);

    jest.useRealTimers();
});
