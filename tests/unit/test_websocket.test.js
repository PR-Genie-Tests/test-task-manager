import WebSocketClient from '../../frontend/services/websocket';

test('WebSocket client connects and sends message', () => {
  global.WebSocket = class {
    constructor() {
      this.readyState = 1;
      this.send = jest.fn();
      setTimeout(() => this.onopen(), 0);
    }
  };

  const ws = new WebSocketClient('ws://localhost');
  ws.onMessage = jest.fn();
  ws.connect();

  const data = { type: 'test' };
  ws.send(data);

  expect(ws.ws.send).toHaveBeenCalledWith(JSON.stringify(data));
});
