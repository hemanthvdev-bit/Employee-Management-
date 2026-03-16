import { useState, useEffect } from 'react';
import {
  getEmpStats, getEmployees, deleteEmployee,
  getDepartments, createDepartment, deleteDepartment,
  getLeaves, getAllLeaves, createLeave, updateLeave, deleteLeave, getLeaveStats,
  getAnnouncements, createAnnouncement, deleteAnnouncement, getMe
} from '../api/empApi';

const LEAVE_TYPES = ['sick', 'vacation', 'personal', 'maternity'];

export default function Dashboard({ token, onLogout }) {
  const [tab, setTab]                 = useState('overview');
  const [me, setMe]                   = useState(null);
  const [empStats, setEmpStats]       = useState({});
  const [leaveStats, setLeaveStats]   = useState({});
  const [employees, setEmployees]     = useState([]);
  const [departments, setDepartments] = useState([]);
  const [myLeaves, setMyLeaves]       = useState([]);
  const [allLeaves, setAllLeaves]     = useState([]);
  const [announcements, setAnnouncements] = useState([]);

  const [leaveForm, setLeaveForm]     = useState({ leave_type: 'vacation', start_date: '', end_date: '', reason: '' });
  const [deptForm, setDeptForm]       = useState({ name: '', description: '' });
  const [annForm, setAnnForm]         = useState({ title: '', content: '' });
  const [msg, setMsg]                 = useState('');

  const notify = (m) => { setMsg(m); setTimeout(() => setMsg(''), 2500); };

  const load = async () => {
    const [m, es, ls, emps, depts, ml, al, anns] = await Promise.all([
      getMe(token), getEmpStats(token), getLeaveStats(token),
      getEmployees(token), getDepartments(token),
      getLeaves(token), getAllLeaves(token), getAnnouncements(token)
    ]);
    setMe(m); setEmpStats(es); setLeaveStats(ls);
    setEmployees(Array.isArray(emps) ? emps : []);
    setDepartments(Array.isArray(depts) ? depts : []);
    setMyLeaves(Array.isArray(ml) ? ml : []);
    setAllLeaves(Array.isArray(al) ? al : []);
    setAnnouncements(Array.isArray(anns) ? anns : []);
  };

  useEffect(() => { load(); }, []);

  const handleLeaveSubmit = async (e) => {
    e.preventDefault();
    await createLeave(token, leaveForm);
    setLeaveForm({ leave_type: 'vacation', start_date: '', end_date: '', reason: '' });
    load(); notify('Leave request submitted!');
  };

  const handleDeptSubmit = async (e) => {
    e.preventDefault();
    await createDepartment(token, deptForm);
    setDeptForm({ name: '', description: '' });
    load(); notify('Department created!');
  };

  const handleAnnSubmit = async (e) => {
    e.preventDefault();
    await createAnnouncement(token, annForm);
    setAnnForm({ title: '', content: '' });
    load(); notify('Announcement posted!');
  };

  const statusColor = (s) => {
    if (s === 'approved') return '#86efac';
    if (s === 'rejected') return '#fca5a5';
    return '#fcd34d';
  };

  return (
    <div className="dashboard">
      <header className="dash-header">
        <h1>👥 StaffHub</h1>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          {me && <span style={{ color: '#94a3b8', fontSize: '0.9rem' }}>👤 {me.full_name} · <span style={{ color: '#6366f1' }}>{me.role}</span></span>}
          <button className="logout-btn" onClick={onLogout}>Logout</button>
        </div>
      </header>

      {msg && <div className="success" style={{ marginBottom: '1rem' }}>{msg}</div>}

      {/* Stats */}
      <div className="stats-row">
        <div className="stat-card"><div className="stat-num">{empStats.total ?? 0}</div><div className="stat-label">Total Employees</div></div>
        <div className="stat-card"><div className="stat-num">{empStats.active ?? 0}</div><div className="stat-label">Active</div></div>
        <div className="stat-card"><div className="stat-num">{leaveStats.pending ?? 0}</div><div className="stat-label">Pending Leaves</div></div>
        <div className="stat-card"><div className="stat-num">${empStats.avg_salary ?? 0}</div><div className="stat-label">Avg Salary</div></div>
      </div>

      {/* Tabs */}
      <div className="tab-row">
        {['overview', 'employees', 'leaves', 'departments', 'announcements'].map(t => (
          <button key={t} className={tab === t ? 'active' : ''} onClick={() => setTab(t)}>
            {t === 'overview' ? '📊 Overview' : t === 'employees' ? '👤 Employees' : t === 'leaves' ? '🏖️ Leaves' : t === 'departments' ? '🏢 Departments' : '📢 Announcements'}
          </button>
        ))}
      </div>

      {/* OVERVIEW */}
      {tab === 'overview' && (
        <div className="task-list">
          <div className="form-section">
            <h2>📢 Latest Announcements</h2>
            {announcements.length === 0 && <p className="empty">No announcements yet.</p>}
            {announcements.slice(0, 3).map(a => (
              <div key={a.id} className="task-card" style={{ marginTop: '0.75rem' }}>
                <div className="task-top"><span className="task-title">{a.title}</span></div>
                <p className="task-desc">{a.content}</p>
                <div className="task-bottom"><span className="task-date">{new Date(a.created_at).toLocaleDateString()}</span></div>
              </div>
            ))}
          </div>
          <div className="form-section">
            <h2>🏖️ My Recent Leave Requests</h2>
            {myLeaves.length === 0 && <p className="empty">No leave requests yet.</p>}
            {myLeaves.slice(0, 3).map(l => (
              <div key={l.id} className="task-card" style={{ marginTop: '0.75rem' }}>
                <div className="task-top">
                  <span className="task-title">{l.leave_type.toUpperCase()} Leave</span>
                  <span style={{ color: statusColor(l.status), fontWeight: 700, fontSize: '0.85rem' }}>{l.status.toUpperCase()}</span>
                </div>
                <div className="task-bottom">
                  <span className="task-date">{l.start_date} → {l.end_date}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* EMPLOYEES */}
      {tab === 'employees' && (
        <div className="task-list">
          {employees.length === 0 && <p className="empty">No employees found.</p>}
          {employees.map(emp => (
            <div key={emp.id} className="task-card">
              <div className="task-top">
                <span className="task-title">{emp.full_name}</span>
                <span className={`badge ${emp.is_active ? 'approved' : 'rejected'}`}>{emp.is_active ? 'Active' : 'Inactive'}</span>
              </div>
              <p className="task-desc">📧 {emp.email} · 💼 {emp.position || 'No position'}</p>
              <div className="task-bottom">
                <span className="badge pending">{emp.role}</span>
                {emp.department && <span className="badge active">{emp.department.name}</span>}
                <span className="task-date" style={{ marginLeft: 'auto' }}>${emp.salary.toLocaleString()}/yr</span>
                <button className="del" style={{ padding: '0.3rem 0.75rem', border: 'none', borderRadius: '6px', background: '#450a0a', color: '#fca5a5', cursor: 'pointer', fontSize: '0.8rem' }}
                  onClick={() => deleteEmployee(token, emp.id).then(load)}>Remove</button>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* LEAVES */}
      {tab === 'leaves' && (
        <>
          <div className="form-section">
            <h2>Request Leave</h2>
            <form onSubmit={handleLeaveSubmit} className="task-form">
              <div className="form-row">
                <select value={leaveForm.leave_type} onChange={e => setLeaveForm({ ...leaveForm, leave_type: e.target.value })}>
                  {LEAVE_TYPES.map(t => <option key={t} value={t}>{t.charAt(0).toUpperCase() + t.slice(1)}</option>)}
                </select>
                <input type="date" value={leaveForm.start_date} onChange={e => setLeaveForm({ ...leaveForm, start_date: e.target.value })} required />
                <input type="date" value={leaveForm.end_date} onChange={e => setLeaveForm({ ...leaveForm, end_date: e.target.value })} required />
              </div>
              <input placeholder="Reason (optional)" value={leaveForm.reason} onChange={e => setLeaveForm({ ...leaveForm, reason: e.target.value })} />
              <div className="form-row"><button type="submit">Submit Request</button></div>
            </form>
          </div>

          <h2 style={{ marginBottom: '1rem', color: '#94a3b8' }}>All Leave Requests</h2>
          <div className="task-list">
            {allLeaves.length === 0 && <p className="empty">No leave requests found.</p>}
            {allLeaves.map(l => (
              <div key={l.id} className="task-card">
                <div className="task-top">
                  <span className="task-title">{l.leave_type.toUpperCase()} Leave · Employee #{l.employee_id}</span>
                  <span style={{ color: statusColor(l.status), fontWeight: 700, fontSize: '0.85rem' }}>{l.status.toUpperCase()}</span>
                </div>
                {l.reason && <p className="task-desc">{l.reason}</p>}
                <div className="task-bottom">
                  <span className="task-date">{l.start_date} → {l.end_date}</span>
                  {l.status === 'pending' && (
                    <>
                      <button style={{ padding: '0.3rem 0.75rem', border: 'none', borderRadius: '6px', background: '#052e16', color: '#86efac', cursor: 'pointer', fontSize: '0.8rem', fontWeight: 600 }}
                        onClick={() => updateLeave(token, l.id, { status: 'approved' }).then(load)}>Approve</button>
                      <button style={{ padding: '0.3rem 0.75rem', border: 'none', borderRadius: '6px', background: '#450a0a', color: '#fca5a5', cursor: 'pointer', fontSize: '0.8rem', fontWeight: 600 }}
                        onClick={() => updateLeave(token, l.id, { status: 'rejected' }).then(load)}>Reject</button>
                    </>
                  )}
                </div>
              </div>
            ))}
          </div>
        </>
      )}

      {/* DEPARTMENTS */}
      {tab === 'departments' && (
        <>
          <div className="form-section">
            <h2>Add Department</h2>
            <form onSubmit={handleDeptSubmit} className="task-form">
              <div className="form-row">
                <input placeholder="Department name *" value={deptForm.name} onChange={e => setDeptForm({ ...deptForm, name: e.target.value })} required />
                <input placeholder="Description" value={deptForm.description} onChange={e => setDeptForm({ ...deptForm, description: e.target.value })} />
                <button type="submit">Add</button>
              </div>
            </form>
          </div>
          <div className="task-list">
            {departments.length === 0 && <p className="empty">No departments yet.</p>}
            {departments.map(d => (
              <div key={d.id} className="task-card">
                <div className="task-top">
                  <span className="task-title">🏢 {d.name}</span>
                  <button className="del" style={{ padding: '0.3rem 0.75rem', border: 'none', borderRadius: '6px', background: '#450a0a', color: '#fca5a5', cursor: 'pointer', fontSize: '0.8rem' }}
                    onClick={() => deleteDepartment(token, d.id).then(load)}>Delete</button>
                </div>
                {d.description && <p className="task-desc">{d.description}</p>}
                <div className="task-bottom"><span className="task-date">Created: {new Date(d.created_at).toLocaleDateString()}</span></div>
              </div>
            ))}
          </div>
        </>
      )}

      {/* ANNOUNCEMENTS */}
      {tab === 'announcements' && (
        <>
          <div className="form-section">
            <h2>Post Announcement</h2>
            <form onSubmit={handleAnnSubmit} className="task-form">
              <input placeholder="Title *" value={annForm.title} onChange={e => setAnnForm({ ...annForm, title: e.target.value })} required />
              <textarea placeholder="Content *" value={annForm.content} onChange={e => setAnnForm({ ...annForm, content: e.target.value })} required style={{ width: '100%', padding: '0.75rem 1rem', background: '#0f172a', border: '1px solid #334155', borderRadius: '8px', color: '#e2e8f0', height: '100px', resize: 'vertical' }} />
              <div className="form-row" style={{ marginTop: '0.75rem' }}><button type="submit">Post</button></div>
            </form>
          </div>
          <div className="task-list">
            {announcements.length === 0 && <p className="empty">No announcements yet.</p>}
            {announcements.map(a => (
              <div key={a.id} className="task-card">
                <div className="task-top">
                  <span className="task-title">📢 {a.title}</span>
                  <button className="del" style={{ padding: '0.3rem 0.75rem', border: 'none', borderRadius: '6px', background: '#450a0a', color: '#fca5a5', cursor: 'pointer', fontSize: '0.8rem' }}
                    onClick={() => deleteAnnouncement(token, a.id).then(load)}>Delete</button>
                </div>
                <p className="task-desc">{a.content}</p>
                <div className="task-bottom"><span className="task-date">{new Date(a.created_at).toLocaleDateString()}</span></div>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}
