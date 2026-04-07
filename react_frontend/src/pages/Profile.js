import { useParams } from 'react-router-dom';

export default function Profile() {
  const { id } = useParams();
  return <div className="p-4">Profile #{id}</div>;
}
