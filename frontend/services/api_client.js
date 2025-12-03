const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

async function apiRequest(endpoint, method = 'GET', body = null, headers = {}) {
    const config = {
        method,
        headers: {
            'Content-Type': 'application/json',
            ...headers
        }
    };
    if (body) {
        config.body = JSON.stringify(body);
    }
    const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.message || 'API request error');
    }
    return response.json();
}

export default {
    get: (endpoint, headers) => apiRequest(endpoint, 'GET', null, headers),
    post: (endpoint, body, headers) => apiRequest(endpoint, 'POST', body, headers),
    put: (endpoint, body, headers) => apiRequest(endpoint, 'PUT', body, headers),
    delete: (endpoint, headers) => apiRequest(endpoint, 'DELETE', null, headers),
};
