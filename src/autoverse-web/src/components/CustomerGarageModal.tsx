import React, { useEffect, useState } from 'react';
import { X, ShieldCheck, Users, Car, Wrench, RefreshCw, QrCode, Award } from 'lucide-react';
import { QRCodeSVG } from 'qrcode.react';
import { apiFetch, formatVnd, type AuthUser } from '../api';

const DEMO_USERS = [
  { label: 'CEO / Admin (Toàn quyền ERP)', email: 'admin@autoverse.vn', type: 'employee' as const, style: 'bg-[#E2C08D]/20 text-[#F3D9A4] border-[#E2C08D]/40' },
  { label: 'Sales Consultant (CRM & Đơn)', email: 'sales@autoverse.vn', type: 'employee' as const, style: 'bg-indigo-500/20 text-indigo-300 border-indigo-500/40' },
  { label: 'Kỹ sư Xưởng & Pin EV', email: 'service@autoverse.vn', type: 'employee' as const, style: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40' },
  { label: 'Tài chính & Hoa hồng', email: 'finance@autoverse.vn', type: 'employee' as const, style: 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40' },
  { label: 'Khách hàng Platinum VIP', email: 'customer@autoverse.vn', type: 'customer' as const, style: 'bg-fuchsia-500/20 text-fuchsia-300 border-fuchsia-500/40' },
];

export const AuthModal: React.FC<{ open: boolean; onClose: () => void; onSuccess: (u: AuthUser) => void }> = ({ open, onClose, onSuccess }) => {
  const [accountType, setAccountType] = useState<'customer' | 'employee'>('customer');
  const [email, setEmail] = useState('customer@autoverse.vn');
  const [password, setPassword] = useState('123456');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  if (!open) return null;

  const login = async (e?: React.FormEvent, ov?: { email: string; type: 'customer' | 'employee' }) => {
    e?.preventDefault();
    setError('');
    setLoading(true);
    try {
      const data = await apiFetch<AuthUser>('/api/auth/login', {
        method: 'POST',
        body: JSON.stringify({
          email: ov ? ov.email : email,
          password: ov ? '123456' : password,
          accountType: ov ? ov.type : accountType,
        }),
      });
      onSuccess(data);
      onClose();
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-[#111114] border border-white/15 rounded-3xl max-w-md w-full p-6 space-y-5 relative">
        <button onClick={onClose} className="absolute top-4 right-4 text-zinc-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
        <div>
          <h3 className="font-display text-xl font-extrabold text-white">Đăng nhập AutoVerse</h3>
          <p className="text-xs text-zinc-400 mt-0.5">Đồng bộ tài khoản xuyên suốt Web Showroom, Mobile App & ERP</p>
        </div>

        <div className="grid grid-cols-2 gap-2">
          <button onClick={() => { setAccountType('customer'); setEmail('customer@autoverse.vn'); }} className={`py-2.5 rounded-xl border text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer ${accountType === 'customer' ? 'border-[#E2C08D] bg-[#E2C08D]/15 text-[#F3D9A4]' : 'border-white/10 text-zinc-400'}`}>
            <Users className="w-4 h-4" /> Khách hàng
          </button>
          <button onClick={() => { setAccountType('employee'); setEmail('admin@autoverse.vn'); }} className={`py-2.5 rounded-xl border text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer ${accountType === 'employee' ? 'border-emerald-500 bg-emerald-500/15 text-emerald-300' : 'border-white/10 text-zinc-400'}`}>
            <ShieldCheck className="w-4 h-4" /> Doanh nghiệp ERP
          </button>
        </div>

        <form onSubmit={login} className="space-y-3 text-xs">
          <input type="email" required value={email} onChange={(e) => setEmail(e.target.value)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/10 text-white" />
          <input type="password" required value={password} onChange={(e) => setPassword(e.target.value)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/10 text-white" />
          {error && <div className="p-2.5 rounded-xl bg-rose-500/15 text-rose-300">{error}</div>}
          <button type="submit" disabled={loading} className="w-full py-3 rounded-xl gold-gradient text-zinc-950 font-extrabold cursor-pointer">
            {loading ? 'Đang đăng nhập...' : 'Đăng nhập'}
          </button>
        </form>

        <div className="pt-2 border-t border-white/10 space-y-2">
          <div className="text-[11px] text-zinc-400 font-semibold">Đăng nhập nhanh Demo (Mật khẩu: 123456):</div>
          <div className="flex flex-wrap gap-1.5">
            {DEMO_USERS.map((d) => (
              <button key={d.email} onClick={() => login(undefined, { email: d.email, type: d.type })} className={`px-2.5 py-1.5 rounded-xl border text-[11px] font-semibold cursor-pointer hover:brightness-125 ${d.style}`}>
                {d.label}
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export const CustomerGaragePage: React.FC<{ user: AuthUser; refreshTrigger: number }> = ({ user, refreshTrigger }) => {
  const [orders, setOrders] = useState<any[]>([]);
  const [testDrives, setTestDrives] = useState<any[]>([]);
  const [services, setServices] = useState<any[]>([]);
  const [tradeMake, setTradeMake] = useState('Mercedes-Benz');
  const [tradeModel, setTradeModel] = useState('C300 AMG');
  const [tradeYear, setTradeYear] = useState(2022);
  const [tradeKm, setTradeKm] = useState(25000);
  const [tradeResult, setTradeResult] = useState<any>(null);

  const loadAll = async () => {
    const [o, t, s] = await Promise.all([
      apiFetch('/api/sales/orders?mineOnly=true'),
      apiFetch('/api/sales/test-drives?mineOnly=true'),
      apiFetch('/api/servicecenter/appointments?mineOnly=true'),
    ]);
    setOrders(o); setTestDrives(t); setServices(s);
  };

  useEffect(() => { loadAll(); }, [refreshTrigger]);

  const submitTradeIn = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiFetch('/api/sales/trade-ins', {
      method: 'POST',
      body: JSON.stringify({ currentVehicleMake: tradeMake, currentVehicleModel: tradeModel, manufactureYear: tradeYear, odometerKm: tradeKm, conditionGrade: 'Excellent', targetModelId: 1 }),
    });
    setTradeResult(res);
  };

  return (
    <div className="max-w-7xl mx-auto px-6 py-10 space-y-8">
      <div className="luxury-card rounded-3xl p-6 flex flex-wrap items-center justify-between gap-4">
        <div>
          <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-[#E2C08D]/20 text-[#F3D9A4] text-xs font-bold">
            <Award className="w-3.5 h-3.5" /> {user.vipTier || 'Platinum'} VIP Member • {user.code}
          </span>
          <h2 className="font-display text-2xl font-extrabold text-white mt-1.5">Garage Cá nhân — {user.fullName}</h2>
        </div>
        <div className="px-5 py-3 rounded-2xl bg-zinc-950 border border-white/10 text-right">
          <div className="text-[11px] text-zinc-400">Điểm tích lũy AutoVerse</div>
          <div className="text-xl font-extrabold text-[#F3D9A4]">{user.loyaltyPoints.toLocaleString()} pts</div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Orders & Test-Drive QR */}
        <div className="lg:col-span-8 space-y-6">
          <div className="luxury-card rounded-3xl p-5 space-y-3">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><Car className="w-4 h-4 text-[#E2C08D]" /> Đơn Đặt cọc & Hợp đồng Mua xe của tôi</h3>
            {orders.length === 0 ? <p className="text-xs text-zinc-500">Chưa có đơn đặt xe nào.</p> : orders.map((o) => (
              <div key={o.orderId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex flex-wrap items-center justify-between gap-3 text-xs">
                <div className="flex items-center gap-3">
                  <img src={o.imageUrl} alt={o.modelName} className="w-20 h-14 object-cover rounded-xl" />
                  <div>
                    <div className="font-mono text-[#E2C08D] font-bold">{o.orderCode} • VIN: {o.vinNumber}</div>
                    <div className="font-bold text-white text-sm">{o.modelName} ({o.fuelType})</div>
                    <div className="text-zinc-400">Nguồn: {o.sourcePlatform} • {o.paymentType === 'Installment' ? `Trả góp ${o.loanTermMonths}T (${formatVnd(o.monthlyInstallment)}/T)` : 'Trả thẳng'}</div>
                  </div>
                </div>
                <div className="text-right">
                  <span className="px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-300 font-bold">{o.status}</span>
                  <div className="font-extrabold text-white mt-1">{formatVnd(o.totalOnRoadPrice)}</div>
                </div>
              </div>
            ))}
          </div>

          <div className="luxury-card rounded-3xl p-5 space-y-3">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><QrCode className="w-4 h-4 text-emerald-400" /> Thẻ QR Lái thử tại Showroom (Đồng bộ Mobile App)</h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {testDrives.map((t) => (
                <div key={t.bookingId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex items-center justify-between gap-3 text-xs">
                  <div className="space-y-1">
                    <div className="font-mono text-emerald-400 font-bold">{t.qrCodeToken}</div>
                    <div className="font-bold text-white">{t.modelName}</div>
                    <div className="text-zinc-400">{t.showroomName}</div>
                    <div className="text-zinc-500">{new Date(t.scheduledAt).toLocaleString('vi-VN')} • {t.status}</div>
                  </div>
                  <div className="bg-white p-1.5 rounded-xl shrink-0"><QRCodeSVG value={t.qrCodeToken} size={64} /></div>
                </div>
              ))}
            </div>
          </div>

          <div className="luxury-card rounded-3xl p-5 space-y-3">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><Wrench className="w-4 h-4 text-cyan-400" /> Lịch sử Bảo dưỡng & Sức khỏe Pin EV</h3>
            {services.map((s) => (
              <div key={s.serviceId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 flex justify-between items-center text-xs">
                <div>
                  <div className="font-bold text-white">{s.serviceCode} — {s.vehicleName} ({s.plateOrVin})</div>
                  <div className="text-zinc-400">{s.serviceType} {s.batteryHealthSoH && <span className="text-emerald-400 font-bold">• Pin SoH: {s.batteryHealthSoH}%</span>}</div>
                </div>
                <div className="text-right">
                  <span className="px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-bold">{s.status}</span>
                  <div className="text-[#F3D9A4] font-bold mt-1">{formatVnd(s.totalCost)}</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Trade-In AI Valuation */}
        <div className="lg:col-span-4 space-y-4">
          <form onSubmit={submitTradeIn} className="luxury-card rounded-3xl p-5 space-y-3 text-xs">
            <h3 className="font-display font-bold text-white text-base flex items-center gap-2"><RefreshCw className="w-4 h-4 text-[#E2C08D]" /> Định giá Thu cũ Đổi mới (Trade-In)</h3>
            <p className="text-zinc-400">Ước tính nhanh giá trị xe xăng/điện cũ để trừ trực tiếp khi lên đời xe mới tại AutoVerse.</p>
            <input required value={tradeMake} onChange={(e) => setTradeMake(e.target.value)} placeholder="Hãng xe (VD: Mercedes, Toyota...)" className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white" />
            <input required value={tradeModel} onChange={(e) => setTradeModel(e.target.value)} placeholder="Dòng xe (VD: GLC 300, Camry...)" className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white" />
            <div className="grid grid-cols-2 gap-2">
              <input type="number" value={tradeYear} onChange={(e) => setTradeYear(Number(e.target.value))} placeholder="Năm SX" className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white" />
              <input type="number" value={tradeKm} onChange={(e) => setTradeKm(Number(e.target.value))} placeholder="Số km ODO" className="px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white" />
            </div>
            <button type="submit" className="w-full py-2.5 rounded-xl gold-gradient text-zinc-950 font-bold cursor-pointer">Định giá AI ngay</button>
            {tradeResult && (
              <div className="p-3.5 rounded-2xl bg-emerald-500/15 border border-emerald-500/40 text-emerald-200">
                <div>Mã hồ sơ: <strong>{tradeResult.requestCode}</strong></div>
                <div className="text-base font-extrabold text-white mt-1">Giá thu cũ ước tính: {formatVnd(tradeResult.estimatedValue)}</div>
              </div>
            )}
          </form>
        </div>
      </div>
    </div>
  );
};
