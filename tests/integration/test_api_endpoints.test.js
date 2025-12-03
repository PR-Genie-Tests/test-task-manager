import apiClient from '../../frontend/services/api_client';

test('GET /tasks returns tasks list', async () => {
    const tasks = await apiClient.get('/tasks');
    expect(tasks).toBeInstanceOf(Array);
    expect(tasks.length).toBeGreaterThan(0);
});

test('POST /tasks creates a new task', async () => {
    const newTask = { name: 'Integration API Test', due_date: '2025-12-31', priority: 3 };
    const result = await apiClient.post('/tasks', newTask);
    expect(result).toHaveProperty('id');
});
