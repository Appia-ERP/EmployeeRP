import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Layout from './components/Layout.tsx';
import Dashboard from './pages/Dashboard.tsx';
import Employees from './pages/Employees.tsx';
import EmployeeDetail from './pages/EmployeeDetail.tsx';
import Managers from './pages/Managers.tsx';
import Attendance from './pages/Attendance.tsx';
import Performance from './pages/Performance.tsx';
import Rewards from './pages/Rewards.tsx';
import Onboarding from './pages/Onboarding.tsx';

function App() {
  return (
    <div className="App">
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="employees" element={<Employees />} />
          <Route path="employees/:id" element={<EmployeeDetail />} />
          <Route path="managers" element={<Managers />} />
          <Route path="attendance" element={<Attendance />} />
          <Route path="performance" element={<Performance />} />
          <Route path="rewards" element={<Rewards />} />
          <Route path="onboarding" element={<Onboarding />} />
        </Route>
      </Routes>
    </div>
  );
}

export default App;
