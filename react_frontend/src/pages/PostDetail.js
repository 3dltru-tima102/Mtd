import { useParams } from 'react-router-dom';

export default function PostDetail() {
  const { id } = useParams();
  return <div className="p-4">Post detail #{id}</div>;
}
