import { useState } from 'react';
import { login } from '../api/empApi';

export default function Login({ onLogin, onSwitch }) {
  const [form, setForm]   = useState({ username: '', password: '' });
  const [error, setError] = useState('');
  const handleSubmit = async (e) => {
    e.preventDefault();
    try { const d = await login(form.username, form.password); onLogin(d.access_token); }
    catch { setError('Invalid username or password'); }
  };
  return (
    <div className="auth-container"><div className="auth-card">
      <div className="logo">👥</div>
      <h1>StaffHub</h1>
      <p className="subtitle">Employee Management System</p>
      {error && <div className="error">{error}</div>}
      <form onSubmit={handleSubmit}>
        <input placeholder="Username" value={form.username} onChange={e => setForm({ ...form, username: e.target.value })} required />
        <input type="password" placeholder="Password" value={form.password} onChange={e => setForm({ ...form, password: e.target.value })} required />
        <button type="submit">Sign In</button>
      </form>
      <p>No account? <span className="link" onClick={onSwitch}>Register</span></p>
    </div></div>
  );
}
