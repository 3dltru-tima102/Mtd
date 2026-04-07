import { useParams } from 'react-router-dom';

export default function StoriesViewer() {
  const { id } = useParams();
  return <div className="p-4">Story viewer #{id}</div>;
}
