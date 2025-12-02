import apiClient from '../../frontend/services/api_client';

test('API returns error gracefully', async () => {
    global.fetch = jest.fn(() => Promise.resolve({
        ok: false,
        json: () => Promise.resolve({ message: 'Internal Server Error' }),
    }));

    await expect(apiClient.get('/fail')).rejects.toThrow('Internal Server Error');
});
