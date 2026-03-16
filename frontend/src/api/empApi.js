const BASE = 'http://localhost:8000/api';
const h = (token) => ({ 'Content-Type': 'application/json', Authorization: `Bearer ${token}` });

// Auth
export const login    = async (u, p) => { const f = new URLSearchParams(); f.append('username', u); f.append('password', p); const r = await fetch(`${BASE}/auth/login`, { method: 'POST', body: f }); if (!r.ok) throw new Error(); return r.json(); };
export const register = async (d)    => { const r = await fetch(`${BASE}/auth/register`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) }); if (!r.ok) throw new Error('Failed'); return r.json(); };

// Employees
export const getMe          = (t)       => fetch(`${BASE}/employees/me`,             { headers: h(t) }).then(r => r.json());
export const getEmployees   = (t, dept='') => fetch(`${BASE}/employees/?department_id=${dept}`, { headers: h(t) }).then(r => r.json());
export const updateEmployee = (t, id, d)   => fetch(`${BASE}/employees/${id}`,       { method: 'PUT',    headers: h(t), body: JSON.stringify(d) }).then(r => r.json());
export const deleteEmployee = (t, id)      => fetch(`${BASE}/employees/${id}`,       { method: 'DELETE', headers: h(t) });
export const getEmpStats    = (t)          => fetch(`${BASE}/employees/stats/summary`,{ headers: h(t) }).then(r => r.json());

// Departments
export const getDepartments   = (t)    => fetch(`${BASE}/departments/`,    { headers: h(t) }).then(r => r.json());
export const createDepartment = (t, d) => fetch(`${BASE}/departments/`,    { method: 'POST',   headers: h(t), body: JSON.stringify(d) }).then(r => r.json());
export const deleteDepartment = (t, id)=> fetch(`${BASE}/departments/${id}`,{ method: 'DELETE', headers: h(t) });

// Leaves
export const getLeaves      = (t)       => fetch(`${BASE}/leaves/`,              { headers: h(t) }).then(r => r.json());
export const getAllLeaves    = (t)       => fetch(`${BASE}/leaves/all`,           { headers: h(t) }).then(r => r.json());
export const createLeave    = (t, d)    => fetch(`${BASE}/leaves/`,              { method: 'POST', headers: h(t), body: JSON.stringify(d) }).then(r => r.json());
export const updateLeave    = (t, id, d)=> fetch(`${BASE}/leaves/${id}`,         { method: 'PUT',  headers: h(t), body: JSON.stringify(d) }).then(r => r.json());
export const deleteLeave    = (t, id)   => fetch(`${BASE}/leaves/${id}`,         { method: 'DELETE', headers: h(t) });
export const getLeaveStats  = (t)       => fetch(`${BASE}/leaves/stats/summary`, { headers: h(t) }).then(r => r.json());

// Announcements
export const getAnnouncements   = (t)    => fetch(`${BASE}/announcements/`,    { headers: h(t) }).then(r => r.json());
export const createAnnouncement = (t, d) => fetch(`${BASE}/announcements/`,    { method: 'POST',   headers: h(t), body: JSON.stringify(d) }).then(r => r.json());
export const deleteAnnouncement = (t, id)=> fetch(`${BASE}/announcements/${id}`,{ method: 'DELETE', headers: h(t) });
