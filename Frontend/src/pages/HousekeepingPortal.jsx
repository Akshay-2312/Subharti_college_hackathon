import React from 'react';
import { useWebSocket } from '../hooks/useWebSocket';
import { Check, ShieldAlert, BadgeCheck } from 'lucide-react';

export default function HousekeepingPortal() {
  const { wheelchairs } = useWebSocket();
  
  // Filter for wheelchairs actively flagged by the system as NEEDS_CLEANING
  const dirtyFleet = wheelchairs.filter(wc => wc.status === 'NEEDS_CLEANING');

  const handleClean = async (id) => {
    try {
      await fetch(`http://127.0.0.1:8000/housekeeping/clean`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          wheelchair_id: id,
          staff_id: "HK-DEMO-STAFF"
        })
      });
      // Component will auto-update when the WebSocket broadcasts the status change
    } catch (err) {
      console.error(err);
      alert('Failed to log cleaning transaction.');
    }
  };

  return (
    <div className="flex-1 px-4 py-8 ml-20 md:ml-64 min-h-screen">
      <div className="max-w-4xl mx-auto">
        <div className="flex justify-between items-end mb-8 border-b border-slate-800 pb-4">
            <div>
                <h1 className="text-4xl font-extrabold text-white mb-2">Hospital Sanitation</h1>
                <p className="text-slate-400">Live Housekeeping Queue</p>
            </div>
            <div className="px-4 py-2 bg-slate-800 rounded-lg text-emerald-400 font-mono font-bold">
                Pending: {dirtyFleet.length}
            </div>
        </div>

        {dirtyFleet.length === 0 ? (
          <div className="glass-panel p-16 text-center rounded-3xl border-emerald-500/20 shadow-emerald-500/10">
            <div className="w-20 h-20 bg-emerald-500/10 rounded-full flex items-center justify-center mx-auto mb-4">
              <BadgeCheck className="w-10 h-10 text-emerald-500" />
            </div>
            <h2 className="text-2xl font-bold text-slate-200 mb-2">All Clear</h2>
            <p className="text-slate-400">No hardware currently flagged for biological / sterile maintenance.</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {dirtyFleet.map((wc) => (
              <div key={wc.wheelchair_id} className="glass-card p-6 border-l-4 border-l-yellow-500 hover:bg-slate-800/80 transition flex flex-col justify-between">
                <div>
                    <div className="flex justify-between items-start mb-4">
                        <div className="flex items-center gap-3">
                            <ShieldAlert className="w-6 h-6 text-yellow-500" />
                            <h3 className="text-xl font-bold text-white tracking-widest">{wc.wheelchair_id}</h3>
                        </div>
                        <span className="px-3 py-1 bg-yellow-500/10 text-yellow-500 text-xs font-black rounded-full ring-1 ring-yellow-500/50">
                            BIOHAZARD
                        </span>
                    </div>
                    
                    <div className="space-y-2 mb-6 text-sm text-slate-300 font-mono bg-slate-900/50 p-3 rounded-lg">
                        <p><span className="text-slate-500">Asset Age:</span> {wc.age_months} Months</p>
                        <p><span className="text-slate-500">Last Zone:</span> {wc.zone}</p>
                        <p><span className="text-slate-500">Usage Tracker:</span> Cycle #{wc.usage_count}</p>
                    </div>
                </div>

                <button 
                  onClick={() => handleClean(wc.wheelchair_id)}
                  className="w-full flex items-center justify-center gap-2 bg-emerald-600/20 hover:bg-emerald-600 text-emerald-400 hover:text-white border border-emerald-500/50 py-3 rounded-xl transition-all"
                >
                  <Check className="w-5 h-5" />
                  <span className="font-bold tracking-wider">MARK STERILIZED</span>
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
