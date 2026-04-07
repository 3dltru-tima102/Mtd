import { Link } from 'react-router-dom';

export default function Chats() {
  return (
    <div className="p-4">
      <h1 className="mb-4 text-xl">Chats</h1>
      <Link className="underline" to="/chats/1">Open chat #1</Link>
    </div>
  );
}
