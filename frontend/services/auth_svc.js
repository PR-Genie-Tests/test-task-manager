import apiClient from './api_client';

const TOKEN_KEY = 'auth_token';

export function login(email, password) {
    return apiClient.post('/auth/login', { email, password }).then(data => {
        localStorage.setItem(TOKEN_KEY, data.token);
        return data;
    });
}

export function logout() {
    localStorage.removeItem(TOKEN_KEY);
}

export function getToken() {
    return localStorage.getItem(TOKEN_KEY);
}

export function isLoggedIn() {
    return Boolean(getToken());
}
