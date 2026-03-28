import React, { useMemo } from 'react';
import { useWebSocket } from '../hooks/useWebSocket';
import { Map, AlertTriangle, Crosshair } from 'lucide-react';

// Maps backend zones to visual CSS boundary percentages (relative to the map container)
const ZONE_BOUNDS = {
  'MAIN_HOSPITAL': { top: 20, left: 30, width: 40, height: 30 },
  'RAK_OPD': { top: 60, left: 10, width: 25, height: 25 },
  'JPNA_TRAUMA': { top: 10, left: 75, width: 20, height: 35 },
  'CN_CENTER': { top: 55, left: 40, width: 25, height: 20 },
  'DR_RP_CENTER': { top: 15, left: 5, width: 20, height: 25 },
  'SURGICAL_BLOCK': { top: 70, left: 70, width: 25, height: 25 },
  'MOTHER_CHILD_BLOCK': { top: 80, left: 40, width: 25, height: 15 },
};

export default function StaffMap() {
  const { wheelchairs } = useWebSocket();

  // Compute a distinct visual hash slightly offsetting dots in the same zone so they don't overlap completely
  const visualFleet = useMemo(() => {
    return wheelchairs.map(wc => {
      const bounds = ZONE_BOUNDS[wc.zone] || { top: 0, left: 0, width: 10, height: 10 };
      
      // Seed predictable jitter based on wheelchair ID
      const jitterA = (wc.wheelchair_id.charCodeAt(3) % 10) / 10;
      const jitterB = (wc.wheelchair_id.charCodeAt(4) % 10) / 10;
      
      return {
        ...wc,
        renderTop: bounds.top + (bounds.height * jitterA),
        renderLeft: bounds.left + (bounds.width * jitterB)
      };
    });
  }, [wheelchairs]);

  // Status visual mapping
  const resolvePulse = (status) => {
    switch(status) {
        case 'IDLE_LOST': return 'bg-red-500 shadow-red-500/50 animate-pulse ring-4 ring-red-500/30';
        case 'MAINTENANCE': return 'bg-yellow-500 shadow-yellow-500/50 ring-4 ring-yellow-500/30';
        case 'IN_USE': return 'bg-blue-400 shadow-blue-400/50';
        case 'NEEDS_CLEANING': return 'bg-purple-500 shadow-purple-500/50';
        default: return 'bg-emerald-400 shadow-emerald-400/50'; // AVAILABLE
    }
  };

  return (
    <div className="flex-1 px-4 py-8 ml-20 md:ml-64 min-h-screen flex flex-col">
      <div className="flex justify-between items-center mb-6">
        <div>
          <h1 className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-blue-500 mb-2">Campus Map</h1>
          <p className="text-slate-400">Live Spatial tracking plotting all {wheelchairs.length} endpoints concurrently.</p>
        </div>
        <div className="flex gap-4">
            <div className="flex items-center gap-2 text-xs text-slate-400 font-mono"><div className="w-3 h-3 bg-red-500 rounded-full animate-pulse" /> LOST / ANOMALY</div>
            <div className="flex items-center gap-2 text-xs text-slate-400 font-mono"><div className="w-3 h-3 bg-yellow-500 rounded-full" /> MAINTENANCE</div>
        </div>
      </div>

      <div className="relative flex-1 bg-slate-900 border border-slate-700/50 rounded-3xl overflow-hidden shadow-2xl">
        {/* Render Fake Hospital Structure Grids */}
        {Object.entries(ZONE_BOUNDS).map(([key, bounds]) => (
            <div 
              key={key} 
              className="absolute border border-slate-800 bg-slate-800/20 text-slate-600/50 font-bold flex items-center justify-center p-4 text-center pointer-events-none transition-all"
              style={{
                top: `${bounds.top}%`,
                left: `${bounds.left}%`,
                width: `${bounds.width}%`,
                height: `${bounds.height}%`
              }}
            >
              {key.replace(/_/g, ' ')}
            </div>
        ))}

        {/* Live Vector Nodes */}
        {visualFleet.map(wc => (
            <div 
              key={wc.wheelchair_id}
              className={`absolute w-4 h-4 rounded-full shadow-lg transition-all duration-1000 transform -translate-x-1/2 -translate-y-1/2 group cursor-crosshair
                ${resolvePulse(wc.status)}
              `}
              style={{
                top: `${wc.renderTop}%`,
                left: `${wc.renderLeft}%`,
              }}
            >
                {/* Tooltip Overlay */}
                <div className="absolute hidden group-hover:block bottom-6 left-1/2 -translate-x-1/2 bg-slate-950 border border-slate-700 p-3 rounded-lg shadow-xl z-50 w-48 text-sm">
                    <p className="font-bold text-white tracking-widest border-b border-slate-800 pb-2 mb-2">{wc.wheelchair_id}</p>
                    <p className="text-slate-400 mb-1">State: <span className="font-bold text-slate-200">{wc.status}</span></p>
                    <p className="text-slate-400 mb-1">RSSI: <span className="font-mono text-cyan-400">{wc.rssi} dBm</span></p>
                    {(wc.status === 'IDLE_LOST' || wc.status === 'MAINTENANCE') && (
                        <div className="mt-3 bg-red-500/10 border border-red-500/30 p-2 rounded flex items-center gap-2">
                           <AlertTriangle className="w-4 h-4 text-red-500" />
                           <span className="text-red-400 text-xs font-bold leading-tight">AI Engine Flagged Anomaly</span>
                        </div>
                    )}
                </div>
            </div>
        ))}
      </div>
    </div>
  );
}
