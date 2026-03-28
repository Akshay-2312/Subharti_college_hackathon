import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { WebSocketProvider } from './hooks/useWebSocket';
import Navigation from './components/Navigation';
import './index.css';

import PatientPortal from './pages/PatientPortal';
import HousekeepingPortal from './pages/HousekeepingPortal';

// Still Placeholder Pages (To be built in Phase 4.3)
const LandingPage = () => (
  <div className="flex-1 flex flex-col items-center justify-center min-h-screen text-center px-4 ml-20 md:ml-64">
    <div className="glass-card p-12 max-w-2xl w-full">
      <h1 className="text-5xl font-extrabold mb-4 text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-emerald-400">Welcome to WheelTrack AIIMS</h1>
      <p className="text-slate-300 text-lg mb-8">Role-based Portals for the 24-Hour Hackathon Demo</p>
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <a href="/patient" className="p-4 rounded-xl bg-slate-800 hover:bg-slate-700 transition font-bold text-blue-400">Patient</a>
        <a href="/staff" className="p-4 rounded-xl bg-slate-800 hover:bg-slate-700 transition font-bold text-indigo-400">Staff Map</a>
        <a href="/housekeeping" className="p-4 rounded-xl bg-slate-800 hover:bg-slate-700 transition font-bold text-emerald-400">Sanitation</a>
        <a href="/admin" className="p-4 rounded-xl bg-slate-800 hover:bg-slate-700 transition font-bold text-red-400">Admin</a>
      </div>
    </div>
  </div>
);
const StaffMap = () => <div className="ml-20 md:ml-64 p-8"><h1 className="text-3xl text-white">Live Staff Map Dashboard</h1></div>;
const AdminView = () => <div className="ml-20 md:ml-64 p-8"><h1 className="text-3xl text-white">AI Administrator Console</h1></div>;

function App() {
  return (
    <WebSocketProvider>
      <BrowserRouter>
        <div className="min-h-screen bg-slate-950 flex font-sans overflow-x-hidden">
          <Navigation />
          <main className="flex-1">
            <Routes>
              <Route path="/" element={<LandingPage />} />
              <Route path="/patient" element={<PatientPortal />} />
              <Route path="/housekeeping" element={<HousekeepingPortal />} />
              <Route path="/staff" element={<StaffMap />} />
              <Route path="/admin" element={<AdminView />} />
            </Routes>
          </main>
        </div>
      </BrowserRouter>
    </WebSocketProvider>
  );
}

export default App;
