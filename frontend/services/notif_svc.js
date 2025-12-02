import apiClient from './api_client';
import { getToken } from './auth_svc';

const authHeaders = () => ({
    Authorization: `Bearer ${getToken()}`
});

export function fetchNotifications() {
    return apiClient.get('/notifications', authHeaders());
}

export function markAsRead(notificationId) {
    return apiClient.put(`/notifications/${notificationId}/read`, {}, authHeaders());
}
