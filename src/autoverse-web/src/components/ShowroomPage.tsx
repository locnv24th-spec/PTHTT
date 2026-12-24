import React, { useEffect, useState, useCallback } from 'react';
import {
  Gauge, ShieldCheck, Sparkles, ArrowRight, Check, Calendar, CreditCard, Scale, BatteryCharging, MapPin, X, SlidersHorizontal,
} from 'lucide-react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, Legend, CartesianGrid } from 'recharts';
import { QRCodeSVG } from 'qrcode.react';
import { apiFetch, formatBillion, formatVnd, type AuthUser } from '../api';
import { CompareAndFinanceSection } from './CompareAndFinanceSection';

interface Props {
  user: AuthUser | null;
  refreshTrigger: number;
  selectedModelIdExternal: number | null;
  clearSelectedExternal: () => void;
  onOpenAuth: () => void;
  onOpenAi: () => void;
  onOpenErp: () => void;
}

export const ShowroomPage: React.FC<Props> = ({
  user, refreshTrigger, selectedModelIdExternal, clearSelectedExternal, onOpenAuth, onOpenAi, onOpenErp,
}) => {
  const [models, setModels] = useState<any[]>([]);
  const [meta, setMeta] = useState<any>({ showrooms: [], promotions: [] });
  const [chargers, setChargers] = useState<any[]>([]);
  const [fuelFilter, setFuelFilter] = useState<'All' | 'EV' | 'Hybrid' | 'Petrol'>('All');
  const [activeModel, setActiveModel] = useState<any | null>(null);

  // Configurator state
  const [selectedOptions, setSelectedOptions] = useState<Record<string, any>>({});
  const [selectedVinId, setSelectedVinId] = useState<number>(0);
  const [paymentType, setPaymentType] = useState<'Full' | 'Installment'>('Installment');
  const [loanMonths, setLoanMonths] = useState<number>(60);
  const [downPct, setDownPct] = useState<number>(20);
  const [promoCode, setPromoCode] = useState('');
  const [actionTab, setActionTab] = useState<'order' | 'testdrive'>('order');
  const [tdShowroomId, setTdShowroomId] = useState<number>(1);
  const [tdDate, setTdDate] = useState<string>(() => {
    const d = new Date(); d.setDate(d.getDate() + 1); d.setHours(10, 0, 0, 0);
    return d.toISOString().slice(0, 16);
  });
  const [modalFeedback, setModalFeedback] = useState<{ ok: boolean; msg: string; qr?: string } | null>(null);

  // TCO Comparator state
  const [tcoA, setTcoA] = useState<number>(1);
  const [tcoB, setTcoB] = useState<number>(6);
  const [annualKm, setAnnualKm] = useState<number>(20000);
  const [tcoData, setTcoData] = useState<any>(null);

  const loadShowroom = useCallback(async () => {
    const [m, mt, ch] = await Promise.all([
      apiFetch('/api/vehicles/models'),
      apiFetch('/api/vehicles/meta'),
      apiFetch('/api/servicecenter/charging-stations'),
    ]);
    setModels(m);
    setMeta(mt);
    setChargers(ch);
  }, []);

  useEffect(() => { loadShowroom(); }, [loadShowroom, refreshTrigger]);

  useEffect(() => {
    apiFetch(`/api/vehicles/tco-compare?modelAId=${tcoA}&modelBId=${tcoB}&annualKm=${annualKm}&years=5`)
      .then(setTcoData).catch(() => {});
  }, [tcoA, tcoB, annualKm]);

  useEffect(() => {
    if (selectedModelIdExternal && models.length > 0) {
      const found = models.find((x) => x.modelId === selectedModelIdExternal);
      if (found) openConfigurator(found);
      clearSelectedExternal();
    }
  }, [selectedModelIdExternal, models, clearSelectedExternal]);

  const openConfigurator = (m: any) => {
    setActiveModel(m);
    setSelectedOptions({});
    setSelectedVinId(m.availableVins?.[0]?.inventoryId || 0);
    setPromoCode(m.fuelType === 'EV' ? 'EVGREEN50' : m.fuelType === 'Hybrid' ? 'HYBRIDVIP3' : 'AUTOVERSE20');
    setModalFeedback(null);
  };

  const filteredModels = models.filter((m) => fuelFilter === 'All' || m.fuelType === fuelFilter);

  const optionsTotal = Object.values(selectedOptions).reduce((s: number, o: any) => s + (o?.priceDelta || 0), 0);
  const activeVin = activeModel?.availableVins?.find((v: any) => v.inventoryId === selectedVinId);
  const baseSelling = activeVin?.sellingPrice || activeModel?.basePrice || 0;
  const regTax = activeModel?.fuelType === 'EV' ? 0 : Math.round(baseSelling * 0.10);
  const estTotal = baseSelling + optionsTotal + regTax;
  const estLoanMonthly = (() => {
    const principal = estTotal * (1 - downPct / 100);
    const r = 0.085 / 12;
    return Math.round(principal * (r * Math.pow(1 + r, loanMonths)) / (Math.pow(1 + r, loanMonths) - 1));
  })();

  const handleDepositOrder = async () => {
    if (!user) { onOpenAuth(); return; }
    if (!selectedVinId) { setModalFeedback({ ok: false, msg: 'Mẫu xe này hiện hết số VIN sẵn giao. Vui lòng đặt lịch lái thử hoặc liên hệ Sales!' }); return; }
    setModalFeedback(null);
    try {
      const res = await apiFetch('/api/sales/orders', {
        method: 'POST',
        body: JSON.stringify({
          inventoryId: selectedVinId,
          optionsPrice: optionsTotal,
          configuredOptionsJson: JSON.stringify(selectedOptions),
          promotionCode: promoCode || null,
          tradeInDeduction: 0,
          paymentType,
          loanTermMonths: paymentType === 'Installment' ? loanMonths : null,
          downPaymentPercent: downPct,
          sourcePlatform: 'Web',
        }),
      });
      setModalFeedback({ ok: true, msg: `${res.message} Mã đơn: ${res.orderCode} • Tiền cọc: ${formatVnd(res.depositAmount)}` });
      loadShowroom();
    } catch (err: any) {
      setModalFeedback({ ok: false, msg: err.message });
    }
  };

  const handleBookTestDrive = async () => {
    if (!user) { onOpenAuth(); return; }
    setModalFeedback(null);
    try {
      const res = await apiFetch('/api/sales/test-drives', {
        method: 'POST',
        body: JSON.stringify({
          modelId: activeModel.modelId,
          showroomId: tdShowroomId,
          scheduledAt: tdDate,
          sourcePlatform: 'Web',
          notes: `Đăng ký lái thử ${activeModel.name} từ Web Showroom`,
        }),
      });
      setModalFeedback({ ok: true, msg: res.message, qr: res.qrCodeToken });
    } catch (err: any) {
      setModalFeedback({ ok: false, msg: err.message });
    }
  };

  const fuelBadge = (ft: string) =>
    ft === 'EV'
      ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/40'
      : ft === 'Hybrid'
      ? 'bg-cyan-500/15 text-cyan-300 border-cyan-500/40'
      : 'bg-[#E2C08D]/15 text-[#F3D9A4] border-[#E2C08D]/40';

  return (
    <div className="space-y-16 pb-20">
      {/* FULL-BLEED LUXURY EDITORIAL HERO */}
      <section className="relative min-h-[540px] lg:min-h-[620px] flex items-end overflow-hidden border-b border-white/10">
        <img
          src="/images/hero-showroom.jpg"
          alt="AutoVerse Flagship Showroom"
          className="absolute inset-0 w-full h-full object-cover object-center scale-[1.01]"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-[#09090B] via-[#09090B]/60 to-[#09090B]/30" />
        <div className="absolute inset-0 bg-gradient-to-r from-[#09090B]/90 via-[#09090B]/40 to-transparent" />

        <div className="relative z-10 max-w-7xl mx-auto w-full px-6 py-14 lg:py-20 space-y-6">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-black/50 backdrop-blur border border-[#E2C08D]/40 text-[#F3D9A4] text-[11px] font-bold uppercase tracking-[0.2em]">
            <Sparkles className="w-3.5 h-3.5" /> Flagship EV & Luxury Petrol Atelier • 2026
          </div>
          <h1 className="font-display text-4xl sm:text-5xl lg:text-6xl font-extrabold text-white tracking-tight max-w-3xl leading-[1.08]">
            Kỷ nguyên Trưng bày & Sở hữu <span className="text-[#E2C08D]">Xe Xăng</span> & <span className="text-emerald-400">Xe Điện</span> Thông minh.
          </h1>
          <p className="text-zinc-300 text-sm sm:text-base max-w-2xl leading-relaxed">
            Hệ sinh thái Doanh nghiệp Ô tô thế hệ mới: Tùy biến cấu hình xe trực tuyến theo số khung VIN thực tế, đồng hành cùng <strong>AI Copilot</strong> phân tích TCO 5 năm, đồng bộ thời gian thực giữa <strong>Web Showroom — Mobile App — Cổng Quản trị Doanh nghiệp DMS/ERP</strong>.
          </p>

          <div className="flex flex-wrap items-center gap-3 pt-2">
            <a href="#showroom-gallery" className="px-6 py-3.5 rounded-full gold-gradient text-zinc-950 font-bold text-sm flex items-center gap-2 hover:brightness-110 transition">
              Khám phá Showroom <ArrowRight className="w-4 h-4" />
            </a>
            <button onClick={onOpenAi} className="px-6 py-3.5 rounded-full bg-white/10 backdrop-blur border border-white/20 text-white font-semibold text-sm flex items-center gap-2 hover:bg-white/15 transition cursor-pointer">
              <Sparkles className="w-4 h-4 text-[#E2C08D]" /> Hỏi AI Tư vấn chọn xe
            </button>
            <button onClick={onOpenErp} className="px-5 py-3.5 rounded-full bg-zinc-900/90 border border-emerald-500/40 text-emerald-300 font-semibold text-sm hover:bg-emerald-500/15 transition cursor-pointer">
              Vào Cổng Doanh nghiệp (ERP)
            </button>
          </div>
        </div>
      </section>

      {/* SHOWROOM GALLERY (XE ĐIỆN EV + HYBRID + XE XĂNG PETROL) */}
      <section id="showroom-gallery" className="max-w-7xl mx-auto px-6 space-y-8">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <div className="text-[11px] uppercase tracking-[0.22em] text-[#E2C08D] font-bold">Curated Collection</div>
            <h2 className="font-display text-3xl font-extrabold text-white mt-1">Showroom Trưng bày Xe Xăng & Xe Điện</h2>
          </div>

          <div className="flex flex-wrap gap-2 bg-zinc-900/90 p-1.5 rounded-2xl border border-white/10">
            {([
              { id: 'All', label: 'Tất cả dòng xe' },
              { id: 'EV', label: '⚡ Thuần Điện (EV)' },
              { id: 'Hybrid', label: '🔋 Hybrid (PHEV)' },
              { id: 'Petrol', label: '🔥 Xe Xăng (ICE)' },
            ] as const).map((tab) => (
              <button
                key={tab.id}
                onClick={() => setFuelFilter(tab.id)}
                className={`px-4 py-2 rounded-xl text-xs font-bold transition cursor-pointer ${
                  fuelFilter === tab.id ? 'gold-gradient text-zinc-950' : 'text-zinc-400 hover:text-white'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredModels.map((m) => (
            <div key={m.modelId} className="luxury-card rounded-3xl overflow-hidden flex flex-col justify-between group transition duration-300">
              <div>
                <div className="relative h-56 overflow-hidden bg-zinc-950">
                  <img src={m.imageUrl} alt={m.name} className="w-full h-full object-cover group-hover:scale-105 transition duration-500" />
                  <div className="absolute inset-0 bg-gradient-to-t from-[#111114] via-transparent to-transparent" />
                  <div className="absolute top-3.5 left-3.5 flex gap-2">
                    <span className={`px-2.5 py-1 rounded-full border text-[10px] font-bold backdrop-blur ${fuelBadge(m.fuelType)}`}>
                      {m.fuelType === 'EV' ? '⚡ ELECTRIC EV' : m.fuelType === 'Hybrid' ? '🔋 HYBRID PHEV' : '🔥 PETROL ICE'}
                    </span>
                    {m.fuelType === 'EV' && (
                      <span className="px-2.5 py-1 rounded-full bg-black/60 border border-emerald-400/40 text-emerald-300 text-[10px] font-bold">0% Trước bạ</span>
                    )}
                  </div>
                  <div className="absolute top-3.5 right-3.5 px-2.5 py-1 rounded-full bg-black/70 border border-white/10 text-[10px] font-bold text-white">
                    Sẵn {m.availableCount} VIN
                  </div>
                </div>

                <div className="p-5 space-y-3">
                  <div>
                    <div className="text-[11px] uppercase tracking-wider text-zinc-400 font-semibold">{m.brand.name} • {m.category.nameVi}</div>
                    <h3 className="font-display text-xl font-extrabold text-white mt-0.5">{m.name}</h3>
                    <p className="text-xs text-zinc-400 mt-1 line-clamp-2">{m.heroTagline}</p>
                  </div>

                  <div className="grid grid-cols-3 gap-2 pt-1">
                    <div className="p-2.5 rounded-xl bg-zinc-950/90 border border-white/5 text-center">
                      <div className="text-[10px] text-zinc-500">Công suất</div>
                      <div className="text-xs font-extrabold text-white mt-0.5">{m.horsepower} HP</div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-zinc-950/90 border border-white/5 text-center">
                      <div className="text-[10px] text-zinc-500">0–100 km/h</div>
                      <div className="text-xs font-extrabold text-[#E2C08D] mt-0.5">{m.zeroToHundredSec}s</div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-zinc-950/90 border border-white/5 text-center">
                      <div className="text-[10px] text-zinc-500">{m.fuelType === 'EV' ? 'Tầm pin' : 'Tầm chạy'}</div>
                      <div className="text-xs font-extrabold text-emerald-400 mt-0.5">{m.rangeKm} km</div>
                    </div>
                  </div>
                </div>
              </div>

              <div className="px-5 pb-5 pt-2 flex items-center justify-between gap-3 border-t border-white/5">
                <div>
                  <div className="text-[10px] text-zinc-500 uppercase">Giá niêm yết từ</div>
                  <div className="font-display text-lg font-extrabold text-[#F3D9A4]">{formatBillion(m.basePrice)}</div>
                </div>
                <button
                  onClick={() => openConfigurator(m)}
                  className="px-4 py-2.5 rounded-xl bg-white text-zinc-950 hover:bg-[#E2C08D] text-xs font-bold flex items-center gap-1.5 transition cursor-pointer"
                >
                  <SlidersHorizontal className="w-3.5 h-3.5" /> Cấu hình & Đặt xe
                </button>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* SIDE-BY-SIDE 5-YEAR TCO COMPARATOR (XE ĐIỆN VS XE XĂNG) */}
      <section className="max-w-7xl mx-auto px-6">
        <div className="luxury-card rounded-3xl p-6 lg:p-8 space-y-6">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <div>
              <div className="text-[11px] uppercase tracking-[0.22em] text-emerald-400 font-bold flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5" /> Interactive TCO Analytics
              </div>
              <h2 className="font-display text-2xl lg:text-3xl font-extrabold text-white mt-1">So sánh Tổng Chi phí Sở hữu 5 Năm (Xe Điện vs Xe Xăng)</h2>
            </div>

            <div className="flex flex-wrap items-center gap-3 text-xs">
              <select value={tcoA} onChange={(e) => setTcoA(Number(e.target.value))} className="px-3 py-2 rounded-xl bg-zinc-950 border border-emerald-500/40 text-white font-semibold">
                {models.map((m) => <option key={m.modelId} value={m.modelId}>Xe A: {m.name} ({m.fuelType})</option>)}
              </select>
              <span className="text-zinc-500 font-bold">VS</span>
              <select value={tcoB} onChange={(e) => setTcoB(Number(e.target.value))} className="px-3 py-2 rounded-xl bg-zinc-950 border border-[#E2C08D]/40 text-white font-semibold">
                {models.map((m) => <option key={m.modelId} value={m.modelId}>Xe B: {m.name} ({m.fuelType})</option>)}
              </select>
              <div className="flex items-center gap-2 px-3 py-2 rounded-xl bg-zinc-950 border border-white/10">
                <span className="text-zinc-400">Quãng đường/năm:</span>
                <strong className="text-[#E2C08D]">{(annualKm / 1000).toFixed(0)}k km</strong>
                <input type="range" min={10000} max={40000} step={5000} value={annualKm} onChange={(e) => setAnnualKm(Number(e.target.value))} className="w-20 accent-[#E2C08D]" />
              </div>
            </div>
          </div>

          {tcoData && (
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
              <div className="lg:col-span-7 h-72">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={tcoData.comparison} layout="vertical" margin={{ left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#27272A" />
                    <XAxis type="number" stroke="#a1a1aa" fontSize={11} tickFormatter={(v) => `${(v / 1e9).toFixed(1)} Tỷ`} />
                    <YAxis type="category" dataKey="name" stroke="#f4f4f5" fontSize={11} width={150} />
                    <Tooltip contentStyle={{ backgroundColor: '#111114', border: '1px solid #3f3f46', borderRadius: 12, fontSize: 12 }} formatter={(v: any) => formatVnd(Number(v))} />
                    <Legend wrapperStyle={{ fontSize: 11 }} />
                    <Bar dataKey="basePrice" stackId="a" name="Giá mua xe" fill="#E2C08D" />
                    <Bar dataKey="registrationTax" stackId="a" name="Thuế trước bạ" fill="#f43f5e" />
                    <Bar dataKey="energyCost" stackId="a" name="Điện / Xăng 5 năm" fill="#10b981" />
                    <Bar dataKey="maintenanceCost" stackId="a" name="Bảo dưỡng 5 năm" fill="#6366f1" />
                  </BarChart>
                </ResponsiveContainer>
              </div>

              <div className="lg:col-span-5 grid grid-cols-1 sm:grid-cols-2 gap-3">
                {tcoData.comparison.map((c: any) => (
                  <div key={c.modelId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 space-y-2 text-xs">
                    <span className={`px-2 py-0.5 rounded-full border text-[10px] font-bold ${fuelBadge(c.fuelType)}`}>{c.fuelType}</span>
                    <div className="font-display font-bold text-white text-sm">{c.name}</div>
                    <div className="space-y-1 text-zinc-400">
                      <div className="flex justify-between"><span>Trước bạ:</span><strong className="text-white">{formatBillion(c.registrationTax)}</strong></div>
                      <div className="flex justify-between"><span>Năng lượng 5 năm:</span><strong className="text-emerald-400">{formatBillion(c.energyCost)}</strong></div>
                      <div className="flex justify-between"><span>Bảo dưỡng 5 năm:</span><strong className="text-indigo-300">{formatBillion(c.maintenanceCost)}</strong></div>
                      <div className="flex justify-between"><span>Chi phí / km:</span><strong className="text-[#E2C08D]">{formatVnd(c.runningCostPerKm)}/km</strong></div>
                    </div>
                    <div className="pt-2 border-t border-white/10 flex justify-between text-sm font-extrabold text-white">
                      <span>Tổng TCO:</span>
                      <span className="text-[#F3D9A4]">{formatBillion(c.totalTco)}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>

      {/* 3-CAR COMPARISON MATRIX & BANK INSTALLMENT SIMULATOR */}
      <CompareAndFinanceSection models={models} onOpenConfig={openConfigurator} />

      {/* EV SUPERCHARGER NETWORK & SHOWROOMS */}
      <section className="max-w-7xl mx-auto px-6 grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-7 luxury-card rounded-3xl p-6 space-y-4">
          <h3 className="font-display text-lg font-extrabold text-white flex items-center gap-2">
            <BatteryCharging className="w-5 h-5 text-emerald-400" /> Mạng lưới Trạm Sạc Siêu nhanh AutoVerse 350kW (Live)
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {chargers.map((ch) => (
              <div key={ch.stationId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 flex justify-between items-center text-xs">
                <div>
                  <div className="font-bold text-white">{ch.name}</div>
                  <div className="text-zinc-400 mt-0.5">{ch.city} • {ch.connectorType} • {formatVnd(ch.pricePerKwh)}/kWh</div>
                </div>
                <span className={`px-2.5 py-1 rounded-full text-[10px] font-bold ${
                  ch.status === 'Available' ? 'bg-emerald-500/20 text-emerald-300' : ch.status === 'Charging' ? 'bg-amber-500/20 text-amber-300' : 'bg-zinc-800 text-zinc-400'
                }`}>{ch.status}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-5 luxury-card rounded-3xl p-6 space-y-3">
          <h3 className="font-display text-lg font-extrabold text-white flex items-center gap-2">
            <MapPin className="w-5 h-5 text-[#E2C08D]" /> Hệ thống Showroom Flagship 5S
          </h3>
          {meta.showrooms?.map((s: any) => (
            <div key={s.showroomId} className="p-3 rounded-2xl bg-zinc-950 border border-white/10 text-xs">
              <div className="font-bold text-[#F3D9A4]">{s.name}</div>
              <div className="text-zinc-400 mt-0.5">{s.address}</div>
              <div className="text-zinc-500 mt-0.5">Hotline: <strong className="text-white">{s.hotline}</strong></div>
            </div>
          ))}
        </div>
      </section>

      {/* BESPOKE VEHICLE CONFIGURATOR + ONLINE VIN DEPOSIT + TEST DRIVE MODAL */}
      {activeModel && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4 overflow-y-auto">
          <div className="bg-[#111114] border border-[#E2C08D]/30 rounded-3xl max-w-5xl w-full overflow-hidden shadow-2xl grid grid-cols-1 lg:grid-cols-12 my-auto">
            {/* Left Studio Preview */}
            <div className="lg:col-span-6 bg-zinc-950 p-6 flex flex-col justify-between border-b lg:border-b-0 lg:border-r border-white/10">
              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <span className={`px-3 py-1 rounded-full border text-[10px] font-bold ${fuelBadge(activeModel.fuelType)}`}>{activeModel.fuelType}</span>
                  <span className="text-xs font-mono text-zinc-400">{activeModel.modelCode}</span>
                </div>
                <img src={activeModel.imageUrl} alt={activeModel.name} className="w-full h-56 object-cover rounded-2xl border border-white/10" />
                <div>
                  <h3 className="font-display text-2xl font-extrabold text-white">{activeModel.name}</h3>
                  <p className="text-xs text-zinc-400 mt-1 leading-relaxed">{activeModel.description}</p>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center text-xs">
                  <div className="p-2 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">Công suất</div><strong className="text-white">{activeModel.horsepower} HP</strong></div>
                  <div className="p-2 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">0-100 km/h</div><strong className="text-[#E2C08D]">{activeModel.zeroToHundredSec}s</strong></div>
                  <div className="p-2 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">Số chỗ</div><strong className="text-white">{activeModel.Seats || activeModel.seats} chỗ</strong></div>
                  <div className="p-2 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">Bảo hành</div><strong className="text-emerald-400">{activeModel.warrantyYears} năm</strong></div>
                </div>
              </div>

              {/* Swatches */}
              <div className="pt-5 space-y-2.5">
                <div className="text-xs font-bold text-zinc-300">Tùy chọn Màu sơn, Nội thất & Gói Công nghệ:</div>
                <div className="flex flex-wrap gap-2">
                  {activeModel.trimOptions?.map((opt: any) => {
                    const isPicked = selectedOptions[opt.optionType]?.trimOptionId === opt.trimOptionId;
                    return (
                      <button
                        key={opt.trimOptionId}
                        onClick={() => setSelectedOptions((prev) => ({ ...prev, [opt.optionType]: isPicked ? undefined : opt }))}
                        className={`px-3 py-1.5 rounded-xl border text-[11px] flex items-center gap-2 transition cursor-pointer ${
                          isPicked ? 'border-[#E2C08D] bg-[#E2C08D]/15 text-white font-bold' : 'border-white/10 bg-zinc-900 text-zinc-300'
                        }`}
                      >
                        {opt.colorHex && <span className="w-3 h-3 rounded-full border border-white/40" style={{ backgroundColor: opt.colorHex }} />}
                        <span>{opt.optionName}</span>
                        {opt.priceDelta > 0 && <span className="text-[#E2C08D]">+{formatBillion(opt.priceDelta)}</span>}
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>

            {/* Right Checkout / Test-Drive Panel */}
            <div className="lg:col-span-6 p-6 flex flex-col justify-between space-y-4 relative">
              <button onClick={() => setActiveModel(null)} className="absolute top-4 right-4 p-1.5 rounded-xl text-zinc-400 hover:text-white hover:bg-white/10 cursor-pointer">
                <X className="w-5 h-5" />
              </button>

              <div className="space-y-4">
                <div className="flex bg-zinc-950 p-1 rounded-2xl border border-white/10 mr-8">
                  <button onClick={() => { setActionTab('order'); setModalFeedback(null); }} className={`flex-1 py-2 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer ${actionTab === 'order' ? 'gold-gradient text-zinc-950' : 'text-zinc-400'}`}>
                    <CreditCard className="w-3.5 h-3.5" /> Đặt cọc giữ số VIN Online
                  </button>
                  <button onClick={() => { setActionTab('testdrive'); setModalFeedback(null); }} className={`flex-1 py-2 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer ${actionTab === 'testdrive' ? 'bg-emerald-500 text-zinc-950' : 'text-zinc-400'}`}>
                    <Calendar className="w-3.5 h-3.5" /> Đặt lịch Lái thử (QR)
                  </button>
                </div>

                {actionTab === 'order' ? (
                  <div className="space-y-3 text-xs">
                    <div>
                      <label className="text-zinc-400 block mb-1">Chọn xe theo Số khung VIN sẵn kho:</label>
                      <select value={selectedVinId} onChange={(e) => setSelectedVinId(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/10 text-white">
                        {activeModel.availableVins?.length === 0 ? (
                          <option value={0}>Hết số VIN sẵn giao — Vui lòng liên hệ đặt nhà máy</option>
                        ) : (
                          activeModel.availableVins.map((v: any) => (
                            <option key={v.inventoryId} value={v.inventoryId}>
                              VIN: {v.vinNumber} • {v.exteriorColor} ({v.showroomCity}) — {formatBillion(v.sellingPrice)}
                            </option>
                          ))
                        )}
                      </select>
                    </div>

                    <div className="grid grid-cols-2 gap-2">
                      <button onClick={() => setPaymentType('Installment')} className={`py-2 rounded-xl border font-bold cursor-pointer ${paymentType === 'Installment' ? 'border-[#E2C08D] bg-[#E2C08D]/15 text-[#F3D9A4]' : 'border-white/10 text-zinc-400'}`}>Trả góp Ngân hàng (8.5%)</button>
                      <button onClick={() => setPaymentType('Full')} className={`py-2 rounded-xl border font-bold cursor-pointer ${paymentType === 'Full' ? 'border-[#E2C08D] bg-[#E2C08D]/15 text-[#F3D9A4]' : 'border-white/10 text-zinc-400'}`}>Thanh toán Trả thẳng</button>
                    </div>

                    {paymentType === 'Installment' && (
                      <div className="grid grid-cols-2 gap-2 p-3 rounded-2xl bg-zinc-950 border border-white/10">
                        <div>
                          <label className="text-[11px] text-zinc-400">Trả trước ({downPct}%)</label>
                          <input type="range" min={20} max={70} step={5} value={downPct} onChange={(e) => setDownPct(Number(e.target.value))} className="w-full accent-[#E2C08D]" />
                        </div>
                        <div>
                          <label className="text-[11px] text-zinc-400">Kỳ hạn vay</label>
                          <select value={loanMonths} onChange={(e) => setLoanMonths(Number(e.target.value))} className="w-full mt-0.5 px-2 py-1 rounded-lg bg-zinc-900 border border-white/10 text-white">
                            {[36, 48, 60, 84].map((m) => <option key={m} value={m}>{m} tháng ({m / 12} năm)</option>)}
                          </select>
                        </div>
                        <div className="col-span-2 flex justify-between pt-1 border-t border-white/10">
                          <span className="text-zinc-400">Ước tính góp hàng tháng:</span>
                          <strong className="text-emerald-400 text-sm">{formatVnd(estLoanMonthly)}/tháng</strong>
                        </div>
                      </div>
                    )}

                    <div>
                      <label className="text-zinc-400 block mb-1">Mã Khuyến mãi (VD: EVGREEN50, HYBRIDVIP3, AUTOVERSE20):</label>
                      <input value={promoCode} onChange={(e) => setPromoCode(e.target.value.toUpperCase())} className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white uppercase font-mono" />
                    </div>

                    <div className="p-4 rounded-2xl bg-zinc-950 border border-[#E2C08D]/25 space-y-1.5">
                      <div className="flex justify-between text-zinc-400"><span>Giá xe + Tùy chọn:</span><span className="text-white">{formatVnd(baseSelling + optionsTotal)}</span></div>
                      <div className="flex justify-between text-zinc-400"><span>Lệ phí trước bạ ({activeModel.fuelType === 'EV' ? '0% Ưu đãi EV' : '10%'}):</span><span className={activeModel.fuelType === 'EV' ? 'text-emerald-400 font-bold' : 'text-white'}>{formatVnd(regTax)}</span></div>
                      <div className="flex justify-between text-base font-extrabold text-white pt-2 border-t border-white/10">
                        <span>Tổng lăn bánh dự kiến:</span><span className="text-[#F3D9A4]">{formatVnd(estTotal)}</span>
                      </div>
                      <div className="flex justify-between text-[11px] text-emerald-400">
                        <span>Tiền đặt cọc giữ số VIN (5%):</span><strong>{formatVnd(Math.round(estTotal * 0.05))}</strong>
                      </div>
                    </div>

                    <button onClick={handleDepositOrder} className="w-full py-3.5 rounded-xl gold-gradient text-zinc-950 font-extrabold text-xs flex items-center justify-center gap-2 cursor-pointer hover:brightness-110">
                      <ShieldCheck className="w-4 h-4" /> {user ? 'Xác nhận Đặt cọc & Giữ số VIN ngay' : 'Đăng nhập để Đặt cọc giữ xe'}
                    </button>
                  </div>
                ) : (
                  <div className="space-y-3 text-xs">
                    <div>
                      <label className="text-zinc-400 block mb-1">Chọn Showroom trải nghiệm lái thử:</label>
                      <select value={tdShowroomId} onChange={(e) => setTdShowroomId(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/10 text-white">
                        {meta.showrooms?.map((s: any) => <option key={s.showroomId} value={s.showroomId}>{s.name} ({s.city})</option>)}
                      </select>
                    </div>
                    <div>
                      <label className="text-zinc-400 block mb-1">Ngày & Giờ lái thử mong muốn:</label>
                      <input type="datetime-local" value={tdDate} onChange={(e) => setTdDate(e.target.value)} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/10 text-white" />
                    </div>
                    <button onClick={handleBookTestDrive} className="w-full py-3.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-zinc-950 font-extrabold text-xs flex items-center justify-center gap-2 cursor-pointer">
                      <Gauge className="w-4 h-4" /> {user ? 'Xác nhận Lịch Lái thử & Nhận QR Pass' : 'Đăng nhập để Đặt lịch Lái thử'}
                    </button>
                  </div>
                )}

                {modalFeedback && (
                  <div className={`p-3.5 rounded-2xl border text-xs space-y-2 ${modalFeedback.ok ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200' : 'bg-rose-500/15 border-rose-500/40 text-rose-200'}`}>
                    <div className="font-bold flex items-center gap-1.5"><Check className="w-4 h-4" /> {modalFeedback.msg}</div>
                    {modalFeedback.qr && (
                      <div className="flex items-center gap-3 pt-1">
                        <div className="bg-white p-2 rounded-xl"><QRCodeSVG value={modalFeedback.qr} size={84} /></div>
                        <div className="text-[11px] text-zinc-300">Mã QR này đã tự động đồng bộ sang <strong>Mobile App</strong> & <strong>Quầy Lễ tân Showroom</strong>!</div>
                      </div>
                    )}
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
