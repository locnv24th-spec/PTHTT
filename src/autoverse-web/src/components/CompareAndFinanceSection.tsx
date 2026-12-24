import React, { useEffect, useState } from 'react';
import { ResponsiveContainer, AreaChart, Area, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';
import { Calculator, Layers, CheckCircle2 } from 'lucide-react';
import { apiFetch, formatBillion, formatVnd } from '../api';

export const CompareAndFinanceSection: React.FC<{ models: any[]; onOpenConfig: (m: any) => void }> = ({ models, onOpenConfig }) => {
  const [compareIds, setCompareIds] = useState<number[]>([1, 3, 4]);
  const [loanModelId, setLoanModelId] = useState<number>(1);
  const [downPct, setDownPct] = useState<number>(20);
  const [termMonths, setTermMonths] = useState<number>(60);
  const [rate, setRate] = useState<number>(8.5);
  const [schedule, setSchedule] = useState<any>(null);

  const selectedLoanModel = models.find((m) => m.modelId === loanModelId) || models[0];

  useEffect(() => {
    if (!selectedLoanModel) return;
    apiFetch(`/api/vehicles/loan-schedule?price=${selectedLoanModel.basePrice}&downPaymentPercent=${downPct}&termMonths=${termMonths}&annualRate=${rate}`)
      .then(setSchedule)
      .catch(() => {});
  }, [selectedLoanModel?.modelId, downPct, termMonths, rate]);

  if (models.length < 3) return null;

  const compared = compareIds.map((id) => models.find((m) => m.modelId === id) || models[0]);

  const rows: { label: string; render: (m: any) => string }[] = [
    { label: 'Hệ truyền động', render: (m) => m.fuelType === 'EV' ? 'Thuần Điện 800V (EV)' : m.fuelType === 'Hybrid' ? 'Xăng Lai Điện (Plug-in Hybrid)' : 'Động cơ Xăng Tăng áp (ICE)' },
    { label: 'Giá niêm yết tiêu chuẩn', render: (m) => formatBillion(m.basePrice) },
    { label: 'Lệ phí trước bạ (NĐ 51/2025)', render: (m) => m.fuelType === 'EV' ? '0% (Miễn đến 28/02/2027)' : '10% theo giá niêm yết' },
    { label: 'Công suất / Mô-men xoắn', render: (m) => `${m.horsepower} HP / ${m.torqueNm} Nm` },
    { label: 'Tăng tốc 0–100 km/h', render: (m) => `${m.zeroToHundredSec} giây` },
    { label: 'Tầm hoạt động tối đa', render: (m) => `${m.rangeKm} km` },
    { label: 'Pin / Sạc nhanh 10–80%', render: (m) => m.batteryKwh ? `${m.batteryKwh} kWh (${m.fastChargeMins || 30} phút)` : `Xăng ${m.fuelConsumptionLPer100Km} L/100km` },
    { label: 'Hệ dẫn động / Hộp số', render: (m) => `${m.drivetrain} • ${m.transmission}` },
    { label: 'Số chỗ ngồi / Bảo hành', render: (m) => `${m.seats} chỗ • ${m.warrantyYears} năm` },
    { label: 'Số xe sẵn VIN tại Showroom', render: (m) => `${m.availableCount} xe sẵn giao` },
  ];

  return (
    <div className="max-w-7xl mx-auto px-6 space-y-12">
      {/* 3-VEHICLE SIDE-BY-SIDE COMPARISON MATRIX */}
      <div className="luxury-card rounded-3xl p-6 lg:p-8 space-y-5 overflow-x-auto">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <div className="text-[11px] uppercase tracking-[0.22em] text-[#E2C08D] font-bold flex items-center gap-1.5">
              <Layers className="w-3.5 h-3.5" /> Side-by-Side Spec Matrix
            </div>
            <h2 className="font-display text-2xl lg:text-3xl font-extrabold text-white mt-1">So sánh Thông số 3 Dòng xe (Điện vs Hybrid vs Xăng)</h2>
          </div>
          <div className="flex flex-wrap gap-2 text-xs">
            {[0, 1, 2].map((slot) => (
              <select
                key={slot}
                value={compareIds[slot]}
                onChange={(e) => setCompareIds((prev) => prev.map((v, i) => (i === slot ? Number(e.target.value) : v)))}
                className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/15 text-white font-semibold"
              >
                {models.map((m) => <option key={m.modelId} value={m.modelId}>Xe {slot + 1}: {m.name} ({m.fuelType})</option>)}
              </select>
            ))}
          </div>
        </div>

        <table className="w-full text-xs text-left min-w-[680px]">
          <thead>
            <tr className="border-b border-white/10">
              <th className="py-3 w-56 text-zinc-400">Thông số kỹ thuật</th>
              {compared.map((m, idx) => (
                <th key={idx} className="py-3 px-3">
                  <img src={m.imageUrl} alt={m.name} className="w-full h-28 object-cover rounded-xl mb-2 border border-white/10" />
                  <div className="font-display text-sm font-extrabold text-white">{m.name}</div>
                  <button onClick={() => onOpenConfig(m)} className="mt-1.5 text-[11px] text-[#E2C08D] hover:underline font-bold cursor-pointer">
                    Cấu hình & Đặt xe →
                  </button>
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {rows.map((r) => (
              <tr key={r.label} className="hover:bg-white/[0.02]">
                <td className="py-2.5 text-zinc-400 font-medium">{r.label}</td>
                {compared.map((m, idx) => (
                  <td key={idx} className="py-2.5 px-3 font-semibold text-zinc-100">{r.render(m)}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* BANK INSTALLMENT AMORTIZATION CALCULATOR */}
      <div className="luxury-card rounded-3xl p-6 lg:p-8 space-y-6">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <div className="text-[11px] uppercase tracking-[0.22em] text-cyan-400 font-bold flex items-center gap-1.5">
              <Calculator className="w-3.5 h-3.5" /> AutoVerse Financial Services
            </div>
            <h2 className="font-display text-2xl lg:text-3xl font-extrabold text-white mt-1">Bảng Lịch Trả góp Ngân hàng & Biểu đồ Dư nợ</h2>
          </div>

          <div className="flex flex-wrap gap-2.5 text-xs">
            <select value={loanModelId} onChange={(e) => setLoanModelId(Number(e.target.value))} className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/15 text-white font-semibold">
              {models.map((m) => <option key={m.modelId} value={m.modelId}>{m.name} ({formatBillion(m.basePrice)})</option>)}
            </select>
            <select value={downPct} onChange={(e) => setDownPct(Number(e.target.value))} className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/15 text-white">
              {[20, 30, 40, 50].map((p) => <option key={p} value={p}>Trả trước {p}%</option>)}
            </select>
            <select value={termMonths} onChange={(e) => setTermMonths(Number(e.target.value))} className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/15 text-white">
              {[36, 48, 60, 72, 84].map((t) => <option key={t} value={t}>Vay {t} tháng ({t / 12} năm)</option>)}
            </select>
            <select value={rate} onChange={(e) => setRate(Number(e.target.value))} className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/15 text-white">
              {[7.5, 8.0, 8.5, 9.2].map((r) => <option key={r} value={r}>Lãi suất {r}%/năm</option>)}
            </select>
          </div>
        </div>

        {schedule && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
            <div className="lg:col-span-5 space-y-3">
              <div className="grid grid-cols-2 gap-3 text-xs">
                <div className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10">
                  <div className="text-zinc-400">Trả trước ({schedule.downPaymentPercent}%)</div>
                  <div className="font-display text-lg font-extrabold text-white mt-0.5">{formatBillion(schedule.downPayment)}</div>
                </div>
                <div className="p-3.5 rounded-2xl bg-zinc-950 border border-emerald-500/30">
                  <div className="text-zinc-400">Góp hàng tháng</div>
                  <div className="font-display text-lg font-extrabold text-emerald-400 mt-0.5">{formatVnd(schedule.monthlyPayment)}</div>
                </div>
                <div className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10">
                  <div className="text-zinc-400">Số tiền vay gốc</div>
                  <div className="font-bold text-white mt-0.5">{formatBillion(schedule.principal)}</div>
                </div>
                <div className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10">
                  <div className="text-zinc-400">Tổng lãi dự kiến</div>
                  <div className="font-bold text-[#E2C08D] mt-0.5">{formatBillion(schedule.totalInterest)}</div>
                </div>
              </div>

              <div className="rounded-2xl bg-zinc-950 border border-white/10 p-3 max-h-48 overflow-y-auto text-[11px]">
                <table className="w-full text-left">
                  <thead className="text-zinc-500 border-b border-white/10">
                    <tr><th className="py-1">Kỳ</th><th>Trả gốc</th><th>Trả lãi</th><th className="text-right">Dư nợ cuối năm</th></tr>
                  </thead>
                  <tbody className="divide-y divide-white/5">
                    {schedule.yearlySchedule.map((y: any) => (
                      <tr key={y.year}>
                        <td className="py-1.5 font-bold text-white">{y.year}</td>
                        <td className="text-emerald-400">{formatBillion(y.principalPaid)}</td>
                        <td className="text-[#E2C08D]">{formatBillion(y.interestPaid)}</td>
                        <td className="text-right text-zinc-300 font-mono">{formatBillion(y.remainingBalance)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div className="text-[11px] text-zinc-400 flex items-center gap-1.5">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" /> Liên kết giải ngân 24h với Vietcombank, Techcombank & VPBank.
              </div>
            </div>

            <div className="lg:col-span-7 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={schedule.yearlySchedule}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#27272A" />
                  <XAxis dataKey="year" stroke="#a1a1aa" fontSize={11} />
                  <YAxis stroke="#a1a1aa" fontSize={11} tickFormatter={(v) => `${(v / 1e9).toFixed(1)}B`} />
                  <Tooltip contentStyle={{ backgroundColor: '#111114', border: '1px solid #3f3f46', borderRadius: 12, fontSize: 12 }} formatter={(v: any) => formatVnd(Number(v))} />
                  <Area type="monotone" dataKey="remainingBalance" name="Dư nợ gốc còn lại" stroke="#E2C08D" fill="#E2C08D" fillOpacity={0.18} strokeWidth={2.5} />
                  <Area type="monotone" dataKey="principalPaid" name="Gốc đã trả trong năm" stroke="#10b981" fill="#10b981" fillOpacity={0.22} strokeWidth={2} />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
