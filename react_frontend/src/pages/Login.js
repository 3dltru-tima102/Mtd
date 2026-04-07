import { useState } from 'react';
import { useDispatch } from 'react-redux';

import Button from '../components/Button';
import Input from '../components/Input';
import { login } from '../features/authSlice';

export default function Login() {
  const dispatch = useDispatch();
  const [form, setForm] = useState({ email: '', password: '' });

  return (
    <div className="mx-auto max-w-sm p-4">
      <h1 className="mb-4 text-2xl">Login</h1>
      <Input placeholder="Email" onChange={(e) => setForm({ ...form, email: e.target.value })} />
      <div className="mt-2" />
      <Input type="password" placeholder="Password" onChange={(e) => setForm({ ...form, password: e.target.value })} />
      <div className="mt-4">
        <Button onClick={() => dispatch(login(form))}>Sign in</Button>
      </div>
    </div>
  );
}
