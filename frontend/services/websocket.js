class WebSocketClient {
    constructor(url) {
        this.url = url;
        this.ws = null;
    }

    connect() {
        this.ws = new WebSocket(this.url);
        this.ws.onopen = () => console.log('WebSocket connected');
        this.ws.onmessage = (msg) => this.onMessage(JSON.parse(msg.data));
        this.ws.onclose = () => console.log('WebSocket disconnected');
        this.ws.onerror = (err) => console.error('WebSocket error', err);
    }

    onMessage(message) {
        // Override in subclasses or instances
        console.log('Received message:', message);
    }

    send(data) {
        if (this.ws && this.ws.readyState === WebSocket.OPEN) {
            this.ws.send(JSON.stringify(data));
        }
    }

    close() {
        if (this.ws) {
            this.ws.close();
        }
    }
}

export default WebSocketClient;
