import { useState } from 'react';
import api from '../services/api';
import Input from '../components/Input';
import Button from '../components/Button';

export default function Register() {
  const [form, setForm] = useState({ email: '', username: '', password: '' });

  const submit = async () => {
    await api.post('/auth/register/', form);
    alert('Registered');
  };

  return (
    <div className="mx-auto max-w-sm p-4">
      <h1 className="mb-4 text-2xl">Register</h1>
      <Input placeholder="Email" onChange={(e) => setForm({ ...form, email: e.target.value })} />
      <div className="mt-2" />
      <Input placeholder="Username" onChange={(e) => setForm({ ...form, username: e.target.value })} />
      <div className="mt-2" />
      <Input type="password" placeholder="Password" onChange={(e) => setForm({ ...form, password: e.target.value })} />
      <div className="mt-4">
        <Button onClick={submit}>Create account</Button>
      </div>
    </div>
  );
}
