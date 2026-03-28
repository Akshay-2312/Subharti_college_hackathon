import { useState, useEffect, createContext, useContext } from 'react';

const WebSocketContext = createContext(null);

export const WebSocketProvider = ({ children }) => {
  const [wheelchairs, setWheelchairs] = useState([]);
  const [connectionStatus, setConnectionStatus] = useState('Connecting...');

  useEffect(() => {
    // Note: Assuming backend runs on 127.0.0.1:8000
    const ws = new WebSocket('ws://127.0.0.1:8000/ws');

    ws.onopen = () => {
      setConnectionStatus('Connected');
      console.log('Connected to WheelTrack Live Beacon Stream');
    };

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (Array.isArray(data)) {
          setWheelchairs(data);
        }
      } catch (err) {
        console.error("Live Stream Parse Error:", err);
      }
    };

    ws.onclose = () => {
      setConnectionStatus('Disconnected');
    };

    return () => ws.close();
  }, []);

  return (
    <WebSocketContext.Provider value={{ wheelchairs, connectionStatus }}>
      {children}
    </WebSocketContext.Provider>
  );
};

export const useWebSocket = () => {
  const context = useContext(WebSocketContext);
  if (!context) {
    throw new Error('useWebSocket must be used within a WebSocketProvider');
  }
  return context;
};
