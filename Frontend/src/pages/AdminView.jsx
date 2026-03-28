import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { ServerCrash, ShieldAlert, Cpu, HeartPulse } from 'lucide-react';

export default function AdminView() {
  const [metrics, setMetrics] = useState(null);
  const [prophetData, setProphetData] = useState([]);
  const [zone, setZone] = useState('MAIN_HOSPITAL');
  const [codeRedLoading, setCodeRedLoading] = useState(false);

  useEffect(() => {
    // Polling analytics endpoint
    const fetchAnalytics = async () => {
      try {
        const res = await fetch('http://127.0.0.1:8000/analytics/');
        const data = await res.json();
        setMetrics(data);
      } catch (err) {
        console.error("Analytics Fetch Error:", err);
      }
    };
    
    // Fetch ML Facebook Prophet inference exclusively
    const fetchML = async () => {
        try {
            const res = await fetch(`http://127.0.0.1:8000/analytics/demand-forecast?zone=${zone}&hours=12`);
            const data = await res.json();
            
            // Format Prophet schema ({timestamp, predicted_demand, ...}) for recharts
            const formatted = data.map(d => ({
                time: new Date(d.timestamp).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}),
                Prediction: d.predicted_demand,
                UpperLimit: Math.max(0, d.upper_bound),
                LowerLimit: Math.max(0, d.lower_bound)
            }));
            setProphetData(formatted);
        } catch (err) {
            console.error("Machine Learning Fetch Error:", err);
        }
    };

    fetchAnalytics();
    fetchML();
    const int = setInterval(() => {
        fetchAnalytics(); 
    }, 10000); // 10s generic polling

    return () => clearInterval(int);
  }, [zone]);

  const handleCodeRed = async () => {
    if(!window.confirm("WARNING: This will initiate CODE RED mass reallocation constraints towards the selected zone! Ensure facility compliance before generating the payload.")) return;
    
    setCodeRedLoading(true);
    try {
        await fetch('http://127.0.0.1:8000/emergency/code-red', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ target_zone: zone, staff_id: 'GLOBAL_ADMIN_1' })
        });
        alert('Code Red Protocol Successfully Dispatched!');
    } catch (err) {
        console.error(err);
        alert('Connection dropped executing Code Red logic.');
    } finally {
        setCodeRedLoading(false);
    }
  };

  return (
    <div className="flex-1 px-4 py-8 ml-20 md:ml-64 min-h-screen">
      <div className="flex justify-between items-end mb-8 border-b border-slate-800 pb-4">
        <div>
          <h1 className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-red-400 to-orange-500 mb-2 flex items-center gap-3">
             <Cpu className="w-8 h-8 text-orange-500" />
             AI Administrator Console
          </h1>
          <p className="text-slate-400">Deep-level operational metrics and Prophet Regression charting.</p>
        </div>
        
        <button 
          onClick={handleCodeRed}
          disabled={codeRedLoading}
          className="flex items-center gap-2 bg-red-600 hover:bg-red-500 text-white font-black tracking-widest px-8 py-4 rounded-xl shadow-[0_0_30px_rgba(220,38,38,0.4)] transition-all animate-pulse transform hover:scale-105"
        >
          <ServerCrash className="w-6 h-6" />
          {codeRedLoading ? 'DISPATCHING...' : 'INITIATE CODE RED'}
        </button>
      </div>

      {!metrics ? (
          <div className="flex justify-center p-12 text-blue-500 animate-spin"><Cpu className="w-12 h-12" /></div>
      ) : (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
            <div className="glass-card p-6 border-b-4 border-emerald-500">
                <p className="text-slate-400 font-bold tracking-wider mb-2">OPERATIONAL CAPACITY</p>
                <p className="text-4xl font-black text-white">{metrics.health.active} <span className="text-lg text-emerald-500 font-normal">/ {metrics.total} Unlocked</span></p>
            </div>
            <div className="glass-card p-6 border-b-4 border-yellow-500">
                <p className="text-slate-400 font-bold tracking-wider mb-2">MAINTENANCE PIPELINE</p>
                <p className="text-4xl font-black text-yellow-500">{metrics.health.damaged}</p>
                <p className="text-xs text-yellow-400/50 mt-1 uppercase tracking-tight">Machine-learning constrained</p>
            </div>
            <div className="glass-card p-6 border-b-4 border-red-500">
                <p className="text-slate-400 font-bold tracking-wider mb-2">ISOLATION OUTLIERS</p>
                <p className="text-4xl font-black text-red-500">{metrics.health.lost}</p>
                <p className="text-xs text-red-400/50 mt-1 uppercase tracking-tight">Hardware missing/stolen</p>
            </div>
            <div className="glass-card p-6 border-b-4 border-slate-700">
                <p className="text-slate-400 font-bold tracking-wider mb-2">CONDEMNED</p>
                <p className="text-4xl font-black text-slate-500">{metrics.health.condemned}</p>
            </div>
          </div>
      )}

      {/* Prophet AI Area Chart */}
      <div className="glass-panel p-6 rounded-2xl border-purple-500/20 shadow-[0_0_40px_rgba(168,85,247,0.05)]">
         <div className="flex justify-between items-center mb-6">
            <h2 className="text-2xl font-bold flex items-center gap-2">
                <HeartPulse className="w-6 h-6 text-purple-400" />
                <span className="text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-indigo-400">Prophet Predictive Load Forecast (12H)</span>
            </h2>
            <select 
                className="bg-slate-900 border border-slate-700 text-slate-200 py-2 px-4 rounded-lg focus:outline-none"
                value={zone}
                onChange={(e) => setZone(e.target.value)}
            >
                <option value="MAIN_HOSPITAL">Main Hospital</option>
                <option value="RAK_OPD">RAK Outpatient Dept</option>
                <option value="JPNA_TRAUMA">JPNA Trauma Center</option>
            </select>
         </div>

         <div className="w-full h-[400px]">
            {prophetData.length > 0 ? (
                <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={prophetData}>
                        <defs>
                            <linearGradient id="colorPrediction" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.4}/>
                                <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0}/>
                            </linearGradient>
                            <linearGradient id="colorUpper" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.1}/>
                                <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                            </linearGradient>
                        </defs>
                        <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
                        <XAxis dataKey="time" stroke="#475569" tick={{fill: '#64748b'}} />
                        <YAxis stroke="#475569" tick={{fill: '#64748b'}} />
                        <Tooltip 
                            contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', borderRadius: '0.5rem' }}
                            itemStyle={{ color: '#e2e8f0' }}
                        />
                        <Area type="monotone" dataKey="UpperLimit" stroke="#3b82f6" strokeDasharray="5 5" fillOpacity={1} fill="url(#colorUpper)" />
                        <Area type="monotone" dataKey="Prediction" stroke="#8b5cf6" strokeWidth={3} fillOpacity={1} fill="url(#colorPrediction)" />
                    </AreaChart>
                </ResponsiveContainer>
            ) : (
                <div className="flex h-full items-center justify-center text-slate-500 flex-col gap-2">
                   <Cpu className="w-8 h-8 animate-pulse text-slate-600" />
                   Gathering Facebook Prophet Tensors...
                </div>
            )}
         </div>
      </div>
    </div>
  );
}
