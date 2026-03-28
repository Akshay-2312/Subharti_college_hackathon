import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Users, User, Stethoscope, BriefcaseMedical } from 'lucide-react';
import { useWebSocket } from '../hooks/useWebSocket';

export default function Navigation() {
  const { connectionStatus } = useWebSocket();
  
  return (
    <nav className="fixed top-0 left-0 h-full w-20 md:w-64 glass-panel z-50 flex flex-col justify-between py-6">
      <div className="flex flex-col gap-8 px-4">
        <div className="flex items-center gap-3 justify-center md:justify-start">
          <div className="bg-blue-500 rounded-full p-2 animate-pulse shadow-lg shadow-blue-500/50">
            <BriefcaseMedical className="text-white w-6 h-6" />
          </div>
          <span className="text-xl font-bold glow-text hidden md:block">WheelTrack</span>
        </div>
        
        <div className="flex flex-col gap-4">
          <NavLink to="/" className={({isActive}) => `flex items-center gap-3 p-3 rounded-xl transition-all ${isActive ? 'bg-blue-600 shadow-lg shadow-blue-500/30' : 'hover:bg-slate-800'}`}>
            <LayoutDashboard className="text-blue-100" />
            <span className="text-slate-100 hidden md:block font-medium">Portals</span>
          </NavLink>
          <NavLink to="/patient" className={({isActive}) => `flex items-center gap-3 p-3 rounded-xl transition-all ${isActive ? 'bg-blue-600 shadow-lg shadow-blue-500/30' : 'hover:bg-slate-800'}`}>
            <User className="text-blue-100" />
            <span className="text-slate-100 hidden md:block font-medium">Patient App</span>
          </NavLink>
          <NavLink to="/staff" className={({isActive}) => `flex items-center gap-3 p-3 rounded-xl transition-all ${isActive ? 'bg-blue-600 shadow-lg shadow-blue-500/30' : 'hover:bg-slate-800'}`}>
            <Stethoscope className="text-blue-100" />
            <span className="text-slate-100 hidden md:block font-medium">Staff Map</span>
          </NavLink>
          <NavLink to="/admin" className={({isActive}) => `flex items-center gap-3 p-3 rounded-xl transition-all ${isActive ? 'bg-blue-600 shadow-lg shadow-blue-500/30' : 'hover:bg-slate-800'}`}>
            <Users className="text-blue-100" />
            <span className="text-slate-100 hidden md:block font-medium">Admin CPU</span>
          </NavLink>
        </div>
      </div>
      
      <div className="px-4 text-center pb-4">
         <div className="md:flex items-center gap-2 justify-center md:justify-start p-2 rounded-xl bg-slate-800/50 block">
           <div className={`w-3 h-3 rounded-full mx-auto md:mx-0 ${connectionStatus === 'Connected' ? 'bg-green-500' : 'bg-red-500'} ${connectionStatus === 'Connecting...' ? 'bg-yellow-500 animate-pulse' : ''}`} />
           <span className="text-xs text-slate-400 hidden md:block">{connectionStatus}</span>
         </div>
      </div>
    </nav>
  );
}
