import apiClient from './api_client';
import { getToken } from './auth_svc';

const authHeaders = () => ({
    Authorization: `Bearer ${getToken()}`
});

export function getUserProfile() {
    return apiClient.get('/user/profile', authHeaders());
}

export function updateUserProfile(profileData) {
    return apiClient.put('/user/profile', profileData, authHeaders());
}
