import React, { useState } from 'react';
import { User, Activity, MapPin, CheckCircle2 } from 'lucide-react';

export default function PatientPortal() {
  const [formData, setFormData] = useState({
    patient_name: '',
    zone: 'RAK_OPD',
    age_group: 'adult',
    condition: 'general',
    alone: false,
    language: 'en'
  });
  
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await fetch('http://127.0.0.1:8000/requests/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      if(res.ok) {
        setSubmitted(true);
      }
    } catch (err) {
      console.error(err);
      alert('Network error communicating with WheelTrack systems.');
    } finally {
      setLoading(false);
    }
  };

  if (submitted) {
    return (
      <div className="flex-1 flex items-center justify-center min-h-screen px-4 ml-20 md:ml-64 relative">
        <div className="glass-card p-12 max-w-md w-full text-center border-emerald-500/30">
          <div className="mx-auto w-24 h-24 bg-emerald-500/20 rounded-full flex items-center justify-center mb-6 animate-pulse">
            <CheckCircle2 className="w-12 h-12 text-emerald-400" />
          </div>
          <h2 className="text-3xl font-bold text-white mb-2">Request Confirmed</h2>
          <p className="text-emerald-200 mb-8">An automated AI constraint has dispatched a wheelchair to your zone ({formData.zone}).</p>
          <button onClick={() => setSubmitted(false)} className="px-6 py-3 bg-emerald-600 hover:bg-emerald-500 text-white rounded-xl transition-all shadow-lg shadow-emerald-500/30 font-bold w-full">
            Make Another Request
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="flex-1 px-4 py-12 ml-20 md:ml-64 min-h-screen flex items-center justify-center relative overflow-hidden">
      {/* Decorative Glow */}
      <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-blue-600/20 rounded-full blur-[100px] -z-10 pointer-events-none" />
      <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-indigo-600/20 rounded-full blur-[100px] -z-10 pointer-events-none" />

      <form onSubmit={handleSubmit} className="glass-panel rounded-3xl p-8 max-w-lg w-full z-10 mx-auto border-t border-l border-white/10 shadow-2xl">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-indigo-400 mb-2">Wheelchair Access</h1>
          <p className="text-slate-400 text-sm">Please provide immediate triage details for dynamic dispatch constraints.</p>
        </div>

        <div className="space-y-6">
          {/* Patient Details */}
          <div className="space-y-4">
            <div className="relative">
              <User className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400 w-5 h-5" />
              <input 
                type="text" 
                placeholder="Patient Name (Optional)" 
                className="w-full bg-slate-800/50 border border-slate-700 text-white rounded-xl py-4 pl-12 pr-4 focus:ring-2 focus:ring-blue-500 focus:outline-none transition-all"
                value={formData.patient_name}
                onChange={(e) => setFormData({...formData, patient_name: e.target.value})}
              />
            </div>
            
            <div className="relative">
              <MapPin className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400 w-5 h-5" />
              <select 
                className="w-full bg-slate-800/50 border border-slate-700 text-white rounded-xl py-4 pl-12 pr-4 focus:ring-2 focus:ring-blue-500 focus:outline-none appearance-none"
                value={formData.zone}
                onChange={(e) => setFormData({...formData, zone: e.target.value})}
              >
                <option value="MAIN_HOSPITAL">Main Hospital Block</option>
                <option value="RAK_OPD">RAK Outpatient Dept</option>
                <option value="JPNA_TRAUMA">JPNA Trauma Center</option>
                <option value="CN_CENTER">Cardio-Neuro Center</option>
                <option value="DR_RP_CENTER">Dr. RP Ophthalmic</option>
                <option value="SURGICAL_BLOCK">Surgical Block</option>
                <option value="MOTHER_CHILD_BLOCK">Mother & Child Block</option>
              </select>
            </div>
          </div>

          <hr className="border-slate-700/50" />

          {/* AI Prioritization Constraints */}
          <div className="space-y-4">
            <h3 className="text-slate-300 font-semibold mb-2 flex items-center gap-2">
              <Activity className="w-5 h-5 text-indigo-400" />
              Triage AI Directives
            </h3>
            <div className="grid grid-cols-2 gap-4">
               <select 
                className="w-full bg-slate-800/50 border border-slate-700 text-white rounded-xl py-3 px-4 text-sm"
                value={formData.age_group}
                onChange={(e) => setFormData({...formData, age_group: e.target.value})}
               >
                 <option value="child">Child (0-12)</option>
                 <option value="adult">Adult (13-59)</option>
                 <option value="senior">Senior (60+)</option>
               </select>
               
               <select 
                className="w-full bg-slate-800/50 border border-slate-700 text-white rounded-xl py-3 px-4 text-sm"
                value={formData.condition}
                onChange={(e) => setFormData({...formData, condition: e.target.value})}
               >
                 <option value="general">Generic Assitance</option>
                 <option value="post-surgery">Post-Surgery</option>
                 <option value="disabled">Physically Disabled</option>
               </select>
            </div>
            <label className="flex items-center gap-3 p-4 border border-slate-700 rounded-xl bg-slate-800/30 cursor-pointer hover:bg-slate-700/50 transition">
              <input type="checkbox" className="w-5 h-5 rounded text-blue-500 bg-slate-900 border-slate-600 focus:ring-blue-500 focus:ring-offset-slate-900" checked={formData.alone} onChange={(e) => setFormData({...formData, alone: e.target.checked})} />
              <span className="text-slate-200">Patient is alone (Requires internal escort)</span>
            </label>
          </div>
        </div>

        <button 
          disabled={loading}
          type="submit" 
          className="mt-8 w-full bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold py-4 rounded-xl shadow-lg shadow-blue-500/40 transition-all transform hover:scale-[1.02] active:scale-95 flex justify-center items-center"
        >
          {loading ? 'Processing AI Constraint...' : 'DISPATCH REQUEST'}
        </button>
      </form>
    </div>
  );
}
