import apiClient from '../../frontend/services/api_client';

global.fetch = jest.fn(() =>
  Promise.resolve({
    ok: true,
    json: () => Promise.resolve({ success: true }),
  })
);

describe('apiClient', () => {
  it('should perform GET request', async () => {
    const response = await apiClient.get('/test');
    expect(response.success).toBe(true);
    expect(fetch).toHaveBeenCalledWith(expect.stringContaining('/test'), expect.any(Object));
  });

  it('should throw on non-ok response', async () => {
    fetch.mockImplementationOnce(() =>
      Promise.resolve({ ok: false, json: () => Promise.resolve({ message: 'error' }) })
    );
    await expect(apiClient.get('/fail')).rejects.toThrow('error');
  });
});
