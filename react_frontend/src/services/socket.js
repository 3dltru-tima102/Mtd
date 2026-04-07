export function connectChatSocket(chatId, onMessage) {
  const url = `${import.meta.env.VITE_WS_BASE_URL}/ws/chats/${chatId}/`;
  const socket = new WebSocket(url);
  socket.onmessage = (event) => onMessage(JSON.parse(event.data));
  return socket;
}
