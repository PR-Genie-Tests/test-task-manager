import { fetchTasks } from './task_svc';
import { saveToLocal, loadFromLocal } from './storage_svc';

const SYNC_INTERVAL_MS = 5 * 60 * 1000;

export function startTaskSync() {
    syncTasks();
    return setInterval(syncTasks, SYNC_INTERVAL_MS);
}

async function syncTasks() {
    try {
        const tasks = await fetchTasks();
        saveToLocal('tasks', tasks);
        console.log('Tasks synced');
    } catch (error) {
        console.error('Sync error', error);
    }
}

export function stopTaskSync(syncId) {
    clearInterval(syncId);
}
