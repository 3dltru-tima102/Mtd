import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';

import { connectChatSocket } from '../services/socket';

export default function ChatRoom() {
  const { chatId } = useParams();
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    const socket = connectChatSocket(chatId, (message) => setMessages((prev) => [...prev, message]));
    return () => socket.close();
  }, [chatId]);

  return (
    <div className="p-4">
      <h1 className="mb-3 text-xl">Chat #{chatId}</h1>
      {messages.map((m, i) => <p key={i}>{m.text}</p>)}
    </div>
  );
}
