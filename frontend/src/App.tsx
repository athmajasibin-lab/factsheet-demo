// frontend/src/App.tsx
import { useEffect, useState } from 'react';

interface KpiResponse {
  institution_name: string;
  institution_type: string;
  uhid_percentage: number;
  consultation_percentage: number;
  pharmacy_percentage: number;
  final_score: number;
  rank: number;
}

function App() {
  const [data, setData] = useState<KpiResponse[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  const fetchKpis = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://127.0.0.1:8000/api/v1/dashboard/kpis?year=2026&month=5');
      if (!response.ok) throw new Error("Failed to pull metrics from dashboard API");
      const json = await response.json();
      setData(json);
    } catch (err: any) {
      setError(err.message || "An unexpected error occurred");
    } finally {
      setLoading(false);
    }
  };

  const runSeeder = async () => {
    await fetch('http://127.0.0.1:8000/api/v1/seed', { method: 'POST' });
    fetchKpis();
  };

  useEffect(() => {
    fetchKpis();
  }, []);

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 font-sans antialiased p-8">
      <div className="max-w-6xl mx-auto">
        <header className="flex flex-col md:flex-row md:items-center md:justify-between pb-6 mb-8 border-b border-slate-200">
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-slate-800">State Digital Health Mission</h1>
            <p className="text-slate-500 text-sm mt-1">Live Factsheet Dashboard Analytics & Performance Leaderboard</p>
          </div>
          <div className="flex gap-3 mt-4 md:mt-0">
            <button 
              onClick={runSeeder}
              className="px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg text-sm font-medium shadow-sm transition"
            >
              Seed Mock Data
            </button>
            <button 
              onClick={fetchKpis}
              className="px-4 py-2 bg-white hover:bg-slate-50 text-slate-700 border border-slate-200 rounded-lg text-sm font-medium shadow-sm transition"
            >
              Refresh Table
            </button>
          </div>
        </header>

        {loading && <p className="text-indigo-600 font-medium">Crunching transaction indicators...</p>}
        {error && <p className="text-red-500 bg-red-50 p-4 rounded-lg border border-red-200 font-medium">Error: {error}</p>}

        {!loading && !error && (
          <div className="overflow-hidden bg-white shadow-sm border border-slate-200 rounded-xl">
            <table className="w-full border-collapse text-left text-sm">
              <thead className="bg-slate-50 border-b border-slate-200 font-semibold text-slate-600 uppercase tracking-wider text-xs">
                <tr>
                  <th className="px-6 py-4">Rank</th>
                  <th className="px-6 py-4">Institution Name</th>
                  <th className="px-6 py-4">Type</th>
                  <th className="px-6 py-4 text-right">UHID %</th>
                  <th className="px-6 py-4 text-right">Consultation %</th>
                  <th className="px-6 py-4 text-right">Pharmacy %</th>
                  <th className="px-6 py-4 text-right">Composite Score</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-slate-700">
                {data.map((row) => (
                  <tr key={row.institution_name} className="hover:bg-slate-50/70 transition">
                    <td className="px-6 py-4 font-bold text-slate-900">
                      <span className={`inline-flex items-center justify-center w-6 h-6 rounded-full text-xs ${
                        row.rank === 1 ? 'bg-amber-100 text-amber-800' : 'bg-slate-100 text-slate-700'
                      }`}>
                        {row.rank}
                      </span>
                    </td>
                    <td className="px-6 py-4 font-medium text-slate-900">{row.institution_name}</td>
                    <td className="px-6 py-4">
                      <span className="inline-flex px-2 py-1 rounded text-xs font-semibold bg-blue-50 text-blue-700 uppercase">
                        {row.institution_type}
                      </span>
                    </td>
                    <td className="px-6 py-4 text-right font-mono">{row.uhid_percentage}%</td>
                    <td className="px-6 py-4 text-right font-mono">{row.consultation_percentage}%</td>
                    <td className="px-6 py-4 text-right font-mono">{row.pharmacy_percentage}%</td>
                    <td className="px-6 py-4 text-right font-bold text-indigo-600 font-mono">{row.final_score}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;