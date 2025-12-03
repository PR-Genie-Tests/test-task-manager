import apiClient from './api_client';
import { getToken } from './auth_svc';

const authHeaders = () => ({
    Authorization: `Bearer ${getToken()}`
});

export function fetchTasks(filter = {}) {
    const queryParams = new URLSearchParams(filter).toString();
    return apiClient.get(`/tasks?${queryParams}`, authHeaders());
}

export function createTask(taskData) {
    return apiClient.post('/tasks', taskData, authHeaders());
}

export function updateTask(id, updates) {
    return apiClient.put(`/tasks/${id}`, updates, authHeaders());
}

export function deleteTask(id) {
    return apiClient.delete(`/tasks/${id}`, authHeaders());
}
