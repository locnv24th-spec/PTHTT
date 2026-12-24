import { useEffect, useState, useCallback, useRef } from 'react';
import * as signalR from '@microsoft/signalr';
import { QRCodeSVG } from 'qrcode.react';
import {
  Car, Sparkles, BatteryCharging, User, Send, Zap, Fuel, Radio, CheckCircle2, Calendar, ShieldCheck, LogOut, Award,
} from 'lucide-react';

type MobileTab = 'showroom' | 'ai' | 'charging' | 'garage';

interface MobileUser {
  token: string;
  userId: number;
  code: string;
  fullName: string;
  email: string;
  vipTier?: string;
  loyaltyPoints: number;
}

const fmtB = (v: number) => (v >= 1e9 ? `${(v / 1e9).toFixed(2)} Tỷ` : `${Math.round(v / 1e6)} Tr`);
const fmtVnd = (v: number) => new Intl.NumberFormat('vi-VN').format(Math.round(v || 0)) + ' ₫';

export default function App() {
  const [tab, setTab] = useState<MobileTab>('showroom');
  const [user, setUser] = useState<MobileUser | null>(() => {
    try { return JSON.parse(localStorage.getItem('av_mobile_user') || 'null'); } catch { return null; }
  });
  const [models, setModels] = useState<any[]>([]);
  const [fuel, setFuel] = useState<'All' | 'EV' | 'Hybrid' | 'Petrol'>('All');
  const [chargers, setChargers] = useState<any[]>([]);
  const [myOrders, setMyOrders] = useState<any[]>([]);
  const [myTestDrives, setMyTestDrives] = useState<any[]>([]);
  const [myServices, setMyServices] = useState<any[]>([]);
  const [syncLive, setSyncLive] = useState(false);
  const [banner, setBanner] = useState('');

  // AI Mobile Chat
  const [chatMsgs, setChatMsgs] = useState<{ role: 'user' | 'ai'; text: string }[]>([
    { role: 'ai', text: 'Xin chào! Tôi là **AutoVerse Mobile AI**. Mọi câu hỏi và đơn đặt từ App đều đồng bộ thời gian thực về Web & ERP Doanh nghiệp!' },
  ]);
  const [chatInput, setChatInput] = useState('');
  const [chatLoading, setChatLoading] = useState(false);
  const endRef = useRef<HTMLDivElement>(null);

  const api = useCallback(async (path: string, opts: RequestInit = {}) => {
    const headers: Record<string, string> = { 'Content-Type': 'application/json' };
    if (user?.token) headers['Authorization'] = `Bearer ${user.token}`;
    const res = await fetch(path, { ...opts, headers });
    if (!res.ok) {
      let m = `HTTP ${res.status}`;
      try { const e = await res.json(); m = e.message || m; } catch {}
      throw new Error(m);
    }
    return res.json();
  }, [user?.token]);

  const notify = (m: string) => { setBanner(m); setTimeout(() => setBanner(''), 3500); };

  const loadPublic = useCallback(async () => {
    const [m, ch] = await Promise.all([
      api('/api/vehicles/models'),
      api('/api/servicecenter/charging-stations'),
    ]);
    setModels(m);
    setChargers(ch);
  }, [api]);

  const loadPersonal = useCallback(async () => {
    if (!user) return;
    const [o, td, sv] = await Promise.all([
      api('/api/sales/orders?mineOnly=true'),
      api('/api/sales/test-drives?mineOnly=true'),
      api('/api/servicecenter/appointments?mineOnly=true'),
    ]);
    setMyOrders(o);
    setMyTestDrives(td);
    setMyServices(sv);
  }, [api, user]);

  useEffect(() => { loadPublic(); loadPersonal(); }, [loadPublic, loadPersonal]);

  // SignalR Realtime Sync với Web Showroom & ERP Server (StrictMode safe)
  useEffect(() => {
    let mounted = true;
    const conn = new signalR.HubConnectionBuilder()
      .withUrl('/hubs/autoverse')
      .withAutomaticReconnect()
      .configureLogging(signalR.LogLevel.Warning)
      .build();
    conn.on('DataSynced', (evt: any) => {
      loadPublic();
      loadPersonal();
      notify(`⚡ Đồng bộ từ ${evt?.sourcePlatform || 'Server'}: ${evt?.eventType}`);
    });
    const timer = setTimeout(() => {
      if (mounted) conn.start().then(() => { if (mounted) setSyncLive(true); }).catch(() => {});
    }, 120);
    return () => { mounted = false; clearTimeout(timer); conn.stop().catch(() => {}); };
  }, [loadPublic, loadPersonal]);

  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [chatMsgs]);

  const demoLogin = async () => {
    const res = await api('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email: 'customer@autoverse.vn', password: '123456', accountType: 'customer' }),
    });
    localStorage.setItem('av_mobile_user', JSON.stringify(res));
    setUser(res);
    notify(`Chào mừng ${res.fullName} (${res.vipTier} VIP)!`);
  };

  const quickBookTestDrive = async (m: any) => {
    if (!user) { await demoLogin(); return; }
    try {
      const tomorrow = new Date(); tomorrow.setDate(tomorrow.getDate() + 1); tomorrow.setHours(10, 0, 0, 0);
      const res = await api('/api/sales/test-drives', {
        method: 'POST',
        body: JSON.stringify({ modelId: m.modelId, showroomId: 1, scheduledAt: tomorrow.toISOString(), sourcePlatform: 'MobileApp', notes: 'Đặt nhanh từ AutoVerse Mobile App' }),
      });
      notify(`✓ ${res.message}`);
      setTab('charging');
      loadPersonal();
    } catch (e: any) { notify(e.message); }
  };

  const quickDepositVin = async (m: any) => {
    if (!user) { await demoLogin(); return; }
    const vin = m.availableVins?.[0];
    if (!vin) { notify('Hết số khung VIN sẵn giao!'); return; }
    try {
      const res = await api('/api/sales/orders', {
        method: 'POST',
        body: JSON.stringify({
          inventoryId: vin.inventoryId,
          optionsPrice: 0,
          promotionCode: m.fuelType === 'EV' ? 'EVGREEN50' : 'AUTOVERSE20',
          tradeInDeduction: 0,
          paymentType: 'Installment',
          loanTermMonths: 60,
          downPaymentPercent: 20,
          sourcePlatform: 'MobileApp',
        }),
      });
      notify(`✓ Đặt cọc VIN ${res.vinNumber} thành công! Đã đồng bộ sang Web ERP!`);
      setTab('garage');
      loadPublic();
      loadPersonal();
    } catch (e: any) { notify(e.message); }
  };

  const sendAi = async (preset?: string) => {
    const msg = (preset ?? chatInput).trim();
    if (!msg || chatLoading) return;
    setChatInput('');
    setChatMsgs((p) => [...p, { role: 'user', text: msg }]);
    setChatLoading(true);
    try {
      const res = await api('/api/aicopilot/chat', {
        method: 'POST',
        body: JSON.stringify({ sessionId: 'mobile-sync', message: msg, channel: 'MobileApp', customerId: user?.userId ?? null }),
      });
      setChatMsgs((p) => [...p, { role: 'ai', text: res.reply }]);
    } catch (e: any) {
      setChatMsgs((p) => [...p, { role: 'ai', text: e.message }]);
    } finally { setChatLoading(false); }
  };

  const filtered = models.filter((m) => fuel === 'All' || m.fuelType === fuel);

  return (
    <div className="min-h-screen bg-[#050507] flex justify-center">
      {/* Mobile Device Frame */}
      <div className="w-full max-w-[440px] min-h-screen bg-[#09090B] border-x border-white/10 flex flex-col relative shadow-2xl shadow-black">
        {/* Top Mobile App Bar */}
        <header className="sticky top-0 z-30 bg-[#09090B]/90 backdrop-blur-xl border-b border-white/10 px-4 py-3 flex items-center justify-between">
          <div>
            <div className="font-display font-extrabold text-white tracking-[0.18em] text-sm flex items-center gap-1.5">
              AUTOVERSE <span className="px-1.5 py-0.5 rounded bg-[#E2C08D]/20 text-[#F3D9A4] text-[9px]">ATELIER</span>
            </div>
            <div className="text-[10px] text-zinc-400">Ứng dụng Thành viên &amp; Điều khiển Trực tuyến</div>
          </div>

          <div className="flex items-center gap-2">
            <span className={`px-2 py-0.5 rounded-full text-[9px] font-bold flex items-center gap-1 border ${syncLive ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300' : 'bg-zinc-900 border-white/10 text-zinc-500'}`}>
              <Radio className="w-2.5 h-2.5" /> {syncLive ? 'SYNC' : 'OFF'}
            </span>
            {!user ? (
              <button onClick={demoLogin} className="px-2.5 py-1 rounded-lg gold-btn text-zinc-950 font-bold text-[10px] cursor-pointer">
                Đăng nhập VIP
              </button>
            ) : (
              <button onClick={() => { localStorage.removeItem('av_mobile_user'); setUser(null); }} className="p-1.5 rounded-lg bg-zinc-900 text-zinc-400 cursor-pointer">
                <LogOut className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
        </header>

        {banner && (
          <div className="mx-3 mt-2 p-2.5 rounded-xl bg-emerald-500/15 border border-emerald-500/40 text-emerald-200 text-[11px] font-semibold flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5 shrink-0" /> {banner}
          </div>
        )}

        {/* Main Scrollable Content */}
        <main className="flex-1 overflow-y-auto p-3.5 pb-24 space-y-4">
          {tab === 'showroom' && (
            <>
              <div className="relative rounded-2xl overflow-hidden h-36 border border-white/10">
                <img src="/images/hero-showroom.jpg" alt="AutoVerse" className="w-full h-full object-cover" />
                <div className="absolute inset-0 bg-gradient-to-t from-black/90 via-black/40 to-transparent p-3.5 flex flex-col justify-end">
                  <div className="text-[10px] uppercase tracking-[0.2em] text-[#E2C08D] font-bold">Mobile Showroom</div>
                  <div className="font-display font-extrabold text-white text-lg leading-tight">Xe Điện & Xe Xăng Flagship</div>
                </div>
              </div>

              <div className="flex gap-1.5 overflow-x-auto pb-1">
                {(['All', 'EV', 'Hybrid', 'Petrol'] as const).map((f) => (
                  <button key={f} onClick={() => setFuel(f)} className={`px-3.5 py-1.5 rounded-full text-xs font-bold shrink-0 cursor-pointer ${fuel === f ? 'gold-btn text-zinc-950' : 'bg-zinc-900 text-zinc-400 border border-white/10'}`}>
                    {f === 'All' ? 'Tất cả' : f === 'EV' ? 'Thuần Điện EV' : f === 'Hybrid' ? 'Hybrid PHEV' : 'Động cơ Xăng'}
                  </button>
                ))}
              </div>

              <div className="space-y-3.5">
                {filtered.map((m) => (
                  <div key={m.modelId} className="rounded-2xl bg-[#111114] border border-white/10 overflow-hidden">
                    <div className="relative h-44">
                      <img src={m.imageUrl} alt={m.name} className="w-full h-full object-cover" />
                      <span className="absolute top-2.5 left-2.5 px-2.5 py-0.5 rounded-full bg-black/75 border border-white/15 text-[10px] font-bold text-white flex items-center gap-1">
                        {m.fuelType === 'EV' ? <Zap className="w-3 h-3 text-emerald-400" /> : <Fuel className="w-3 h-3 text-[#E2C08D]" />}
                        {m.fuelType} • Sẵn {m.availableCount} VIN
                      </span>
                    </div>
                    <div className="p-3.5 space-y-2.5">
                      <div className="flex justify-between items-start gap-2">
                        <div>
                          <div className="font-display font-bold text-white text-base">{m.name}</div>
                          <div className="text-[11px] text-zinc-400">{m.horsepower} HP • 0–100: {m.zeroToHundredSec}s • {m.rangeKm} km</div>
                        </div>
                        <div className="font-display font-extrabold text-[#F3D9A4] text-sm shrink-0">{fmtB(m.basePrice)}</div>
                      </div>

                      <div className="grid grid-cols-2 gap-2 pt-1">
                        <button onClick={() => quickBookTestDrive(m)} className="py-2 rounded-xl bg-zinc-900 border border-emerald-500/40 text-emerald-300 text-[11px] font-bold flex items-center justify-center gap-1 cursor-pointer">
                          <Calendar className="w-3.5 h-3.5" /> Lái thử (QR)
                        </button>
                        <button onClick={() => quickDepositVin(m)} className="py-2 rounded-xl gold-btn text-zinc-950 text-[11px] font-extrabold flex items-center justify-center gap-1 cursor-pointer">
                          <ShieldCheck className="w-3.5 h-3.5" /> Đặt cọc VIN
                        </button>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </>
          )}

          {tab === 'ai' && (
            <div className="flex flex-col h-[calc(100vh-150px)]">
              <div className="flex-1 overflow-y-auto space-y-3 pr-1 text-xs">
                {chatMsgs.map((m, i) => (
                  <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-[85%] px-3.5 py-2.5 rounded-2xl leading-relaxed whitespace-pre-line ${m.role === 'user' ? 'bg-[#E2C08D] text-zinc-950 font-semibold' : 'bg-zinc-900 border border-white/10 text-zinc-200'}`}>
                      {m.text.replace(/\*\*/g, '')}
                    </div>
                  </div>
                ))}
                {chatLoading && <div className="text-[11px] text-zinc-400 italic">AI đang phân tích dữ liệu...</div>}
                <div ref={endRef} />
              </div>

              <div className="flex gap-1.5 overflow-x-auto py-2">
                {['So sánh xe điện vs xe xăng', 'SUV 7 chỗ dưới 2 tỷ', 'Khuyến mãi EV'].map((q) => (
                  <button key={q} onClick={() => sendAi(q)} className="shrink-0 px-2.5 py-1 rounded-full bg-zinc-900 border border-white/10 text-[10px] text-zinc-300 cursor-pointer">{q}</button>
                ))}
              </div>

              <form onSubmit={(e) => { e.preventDefault(); sendAi(); }} className="flex gap-2 pt-1">
                <input value={chatInput} onChange={(e) => setChatInput(e.target.value)} placeholder="Hỏi AI Copilot trên Mobile..." className="flex-1 px-3 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-xs text-white" />
                <button type="submit" className="px-3.5 rounded-xl gold-btn text-zinc-950 cursor-pointer"><Send className="w-4 h-4" /></button>
              </form>
            </div>
          )}

          {tab === 'charging' && (
            <div className="space-y-4">
              <h3 className="font-display font-bold text-white text-sm">Trạm Sạc Siêu nhanh EV (Live Status)</h3>
              <div className="space-y-2.5">
                {chargers.map((ch) => (
                  <div key={ch.stationId} className="p-3.5 rounded-2xl bg-[#111114] border border-white/10 flex justify-between items-center text-xs">
                    <div>
                      <div className="font-bold text-white">{ch.name}</div>
                      <div className="text-[11px] text-zinc-400">{ch.city} • {ch.powerKw}kW • {fmtVnd(ch.pricePerKwh)}/kWh</div>
                    </div>
                    <span className={`px-2.5 py-1 rounded-full text-[10px] font-bold ${ch.status === 'Available' ? 'bg-emerald-500/20 text-emerald-300' : 'bg-amber-500/20 text-amber-300'}`}>{ch.status}</span>
                  </div>
                ))}
              </div>

              <h3 className="font-display font-bold text-white text-sm pt-2">Ví QR Pass Lái thử của tôi</h3>
              {!user ? (
                <button onClick={demoLogin} className="w-full py-3 rounded-2xl gold-btn text-zinc-950 font-bold text-xs cursor-pointer">Đăng nhập Khách VIP để xem QR Pass</button>
              ) : (
                <div className="space-y-2.5">
                  {myTestDrives.map((t) => (
                    <div key={t.bookingId} className="p-3.5 rounded-2xl bg-[#111114] border border-white/10 flex justify-between items-center text-xs">
                      <div>
                        <div className="font-mono text-emerald-400 font-bold">{t.qrCodeToken}</div>
                        <div className="font-bold text-white">{t.modelName}</div>
                        <div className="text-[11px] text-zinc-400">{t.showroomName} • {t.status}</div>
                      </div>
                      <div className="bg-white p-1.5 rounded-xl"><QRCodeSVG value={t.qrCodeToken} size={58} /></div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {tab === 'garage' && (
            <div className="space-y-4">
              {!user ? (
                <div className="p-6 rounded-3xl bg-[#111114] border border-white/10 text-center space-y-3">
                  <Award className="w-10 h-10 text-[#E2C08D] mx-auto" />
                  <div className="font-display font-bold text-white">Đăng nhập AutoVerse Mobile</div>
                  <p className="text-xs text-zinc-400">Xem hợp đồng đặt cọc xe, tình trạng sức khỏe pin EV và điểm VIP đồng bộ với Web.</p>
                  <button onClick={demoLogin} className="w-full py-3 rounded-xl gold-btn text-zinc-950 font-extrabold text-xs cursor-pointer">Đăng nhập Thành viên AutoVerse ID</button>
                </div>
              ) : (
                <>
                  <div className="p-4 rounded-2xl bg-gradient-to-r from-[#1E1B16] to-[#111114] border border-[#E2C08D]/30">
                    <div className="text-[10px] text-[#E2C08D] font-bold uppercase">{user.vipTier} VIP • {user.code}</div>
                    <div className="font-display text-lg font-extrabold text-white">{user.fullName}</div>
                    <div className="text-xs text-emerald-400 font-bold mt-1">{user.loyaltyPoints.toLocaleString()} điểm AutoVerse</div>
                  </div>

                  <div className="space-y-2.5">
                    <div className="text-xs font-bold text-zinc-400 uppercase">Đơn Đặt cọc / Hợp đồng xe ({myOrders.length})</div>
                    {myOrders.map((o) => (
                      <div key={o.orderId} className="p-3.5 rounded-2xl bg-[#111114] border border-white/10 text-xs space-y-1">
                        <div className="flex justify-between">
                          <span className="font-mono text-[#E2C08D] font-bold">{o.orderCode}</span>
                          <span className="px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[10px] font-bold">{o.status}</span>
                        </div>
                        <div className="font-bold text-white">{o.modelName} ({o.fuelType})</div>
                        <div className="text-[11px] text-zinc-400">VIN: {o.vinNumber} • Kênh: {o.sourcePlatform}</div>
                        <div className="font-bold text-[#F3D9A4]">{fmtVnd(o.totalOnRoadPrice)}</div>
                      </div>
                    ))}
                  </div>

                  <div className="space-y-2.5">
                    <div className="flex items-center justify-between">
                      <div className="text-xs font-bold text-zinc-400 uppercase">Lịch sử Bảo dưỡng &amp; Pin EV ({myServices.length})</div>
                      <button
                        onClick={async () => {
                          const d = new Date(); d.setDate(d.getDate() + 2); d.setHours(9, 0, 0, 0);
                          await api('/api/servicecenter/appointments', {
                            method: 'POST',
                            body: JSON.stringify({ showroomId: 3, vehicleName: 'Aether X9 Horizon AWD', plateOrVin: '51K-999.88', fuelType: 'EV', serviceType: 'Bảo dưỡng định kỳ & Chẩn đoán Pin SoH (Đặt từ App)', scheduledAt: d.toISOString(), notes: 'Đặt trực tiếp từ Mobile App PWA' }),
                          });
                          notify('✓ Đã đặt lịch Bảo dưỡng 5S & đồng bộ sang Xưởng ERP!');
                          loadPersonal();
                        }}
                        className="px-2.5 py-1 rounded-lg bg-emerald-500/20 border border-emerald-500/40 text-emerald-300 text-[10px] font-bold cursor-pointer"
                      >
                        + Đặt lịch Xưởng 5S
                      </button>
                    </div>
                    {myServices.map((s) => (
                      <div key={s.serviceId} className="p-3.5 rounded-2xl bg-[#111114] border border-white/10 text-xs">
                        <div className="font-bold text-white">{s.vehicleName} ({s.plateOrVin})</div>
                        <div className="text-zinc-400">{s.serviceType}</div>
                        {s.batteryHealthSoH && <div className="text-emerald-400 font-bold mt-1">Sức khỏe Pin SoH: {s.batteryHealthSoH}%</div>}
                      </div>
                    ))}
                  </div>
                </>
              )}
            </div>
          )}
        </main>

        {/* Native Bottom Tab Bar */}
        <nav className="fixed bottom-0 w-full max-w-[440px] bg-[#111114]/95 backdrop-blur-xl border-t border-white/10 grid grid-cols-4 py-2 z-40">
          {([
            { id: 'showroom', label: 'Showroom', icon: <Car className="w-5 h-5" /> },
            { id: 'ai', label: 'AI Copilot', icon: <Sparkles className="w-5 h-5" /> },
            { id: 'charging', label: 'Sạc & QR', icon: <BatteryCharging className="w-5 h-5" /> },
            { id: 'garage', label: 'Garage', icon: <User className="w-5 h-5" /> },
          ] as const).map((item) => (
            <button key={item.id} onClick={() => setTab(item.id)} className={`flex flex-col items-center gap-0.5 py-1 cursor-pointer ${tab === item.id ? 'text-[#E2C08D]' : 'text-zinc-500'}`}>
              {item.icon}
              <span className="text-[10px] font-bold">{item.label}</span>
            </button>
          ))}
        </nav>
      </div>
    </div>
  );
}
