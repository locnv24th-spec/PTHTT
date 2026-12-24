import React, { useEffect, useState } from 'react';
import {
  X, ShieldCheck, Users, Car, Wrench, RefreshCw, QrCode, Award, ChevronDown, ChevronUp, ArrowLeft, Lock, UserPlus, CheckCircle2,
} from 'lucide-react';
import { QRCodeSVG } from 'qrcode.react';
import { apiFetch, formatVnd, type AuthUser } from '../api';

const CORPORATE_ROLES_DIRECTORY = [
  {
    role: 'CEO / Super Admin',
    scope: 'Toàn quyền 18/18 phân hệ (Xem & Chỉnh sửa) • Quản lý Tài khoản Nhân sự, RBAC, AI Ops',
    email: 'admin@autoverse.vn',
    type: 'employee' as const,
  },
  {
    role: 'Giám đốc Showroom (Director)',
    scope: 'Điều hành Kinh doanh, Phê duyệt AI Directive, Quản lý 16 phân hệ (2 phân hệ Hệ thống Read-Only)',
    email: 'director@autoverse.vn',
    type: 'employee' as const,
  },
  {
    role: 'Chuyên viên Tư vấn Bán hàng (Sales)',
    scope: 'Sửa: CRM, Lái thử QR, Hợp đồng, Thu cũ • Chỉ xem (Read-Only): Kho VIN, Khuyến mãi, Hàng đợi SLA',
    email: 'sales@autoverse.vn',
    type: 'employee' as const,
  },
  {
    role: 'Kỹ sư Xưởng 5S & Pin EV (Service)',
    scope: 'Sửa: Lệnh Xưởng 5S, Kho Phụ tùng, Trạm sạc 350kW • Chỉ xem (Read-Only): Kho VIN, BI',
    email: 'service@autoverse.vn',
    type: 'employee' as const,
  },
  {
    role: 'Tài chính, Kế toán & Nhân sự (Finance/HR)',
    scope: 'Sửa: Bảng lương Hoa hồng, Báo cáo Doanh thu, Hợp đồng • Chỉ xem: Danh bạ Nhân sự, Khách VIP',
    email: 'finance@autoverse.vn',
    type: 'employee' as const,
  },
  {
    role: 'Khách hàng Thành viên Platinum VIP',
    scope: 'My AutoVerse Garage: Quản lý Hợp đồng VIN, Thẻ QR Lái thử, Lịch sử Bảo dưỡng 5S & Thu cũ',
    email: 'customer@autoverse.vn',
    type: 'customer' as const,
  },
];

export const AuthModal: React.FC<{
  open: boolean;
  defaultMode?: 'customer' | 'employee';
  onClose: () => void;
  onSuccess: (u: AuthUser) => void;
}> = ({ open, defaultMode = 'customer', onClose, onSuccess }) => {
  const [accountType, setAccountType] = useState<'customer' | 'employee'>(defaultMode);
  const [isRegister, setIsRegister] = useState(false);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [fullName, setFullName] = useState('');
  const [phone, setPhone] = useState('');
  const [city, setCity] = useState('TP. Hồ Chí Minh');
  const [preferredFuel, setPreferredFuel] = useState('EV');
  const [showRoleDirectory, setShowRoleDirectory] = useState(false);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setAccountType(defaultMode);
    setIsRegister(false);
    setError('');
    setShowRoleDirectory(defaultMode === 'employee');
  }, [defaultMode, open]);

  if (!open) return null;

  const handleLogin = async (e?: React.FormEvent, preset?: { email: string; type: 'customer' | 'employee' }) => {
    e?.preventDefault();
    setError('');
    setLoading(true);
    try {
      const data = await apiFetch<AuthUser>('/api/auth/login', {
        method: 'POST',
        body: JSON.stringify({
          email: preset ? preset.email : email,
          password: preset ? '123456' : password,
          accountType: preset ? preset.type : accountType,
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

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const data = await apiFetch<AuthUser>('/api/auth/register', {
        method: 'POST',
        body: JSON.stringify({
          fullName,
          email,
          phone,
          password,
          city,
          preferredFuelType: preferredFuel,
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
    <div className="fixed inset-0 z-50 bg-black/82 backdrop-blur-md flex items-center justify-center p-4 overflow-y-auto" onClick={onClose}>
      <div
        className="bg-[#0E0E12] border border-white/15 rounded-3xl max-w-lg w-full p-7 space-y-5 relative shadow-2xl my-auto"
        onClick={(e) => e.stopPropagation()}
      >
        <button onClick={onClose} className="absolute top-5 right-5 text-zinc-400 hover:text-white cursor-pointer">
          <X className="w-5 h-5" />
        </button>

        <div>
          <div className="text-[10px] uppercase tracking-[0.26em] text-[#D4AF37] font-bold">AutoVerse Identity &amp; Access</div>
          <h3 className="font-display text-2xl font-extrabold text-white mt-1">
            {accountType === 'customer'
              ? isRegister ? 'Đăng ký Thành viên AutoVerse ID' : 'Đăng nhập Thành viên AutoVerse'
              : 'Cổng Xác thực Nhân sự & Quản trị (DMS)'}
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            {accountType === 'customer'
              ? 'Quản lý hợp đồng giữ số VIN, thẻ QR lái thử, lịch bảo dưỡng 5S và ưu đãi hạng thẻ VIP.'
              : 'Hệ thống phân quyền đa cấp theo chức danh (RBAC: Tách biệt Quyền Xem & Quyền Chỉnh sửa).'}
          </p>
        </div>

        {/* Mode Switcher */}
        <div className="grid grid-cols-2 gap-2 p-1 rounded-2xl bg-zinc-950 border border-white/10">
          <button
            type="button"
            onClick={() => { setAccountType('customer'); setError(''); }}
            className={`py-2.5 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 transition cursor-pointer ${
              accountType === 'customer' ? 'gold-gradient text-zinc-950' : 'text-zinc-400 hover:text-white'
            }`}
          >
            <Users className="w-3.5 h-3.5" /> Khách hàng &amp; VIP
          </button>
          <button
            type="button"
            onClick={() => { setAccountType('employee'); setIsRegister(false); setError(''); }}
            className={`py-2.5 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 transition cursor-pointer ${
              accountType === 'employee' ? 'bg-white text-zinc-950' : 'text-zinc-400 hover:text-white'
            }`}
          >
            <ShieldCheck className="w-3.5 h-3.5" /> Nhân sự &amp; Quản trị
          </button>
        </div>

        {accountType === 'customer' && isRegister ? (
          <form onSubmit={handleRegister} className="space-y-3 text-xs">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="text-zinc-400 block mb-1">Họ và tên Quý khách *</label>
                <input required value={fullName} onChange={(e) => setFullName(e.target.value)} placeholder="Nguyễn Minh Hoàng" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white focus:outline-none focus:border-[#D4AF37]" />
              </div>
              <div>
                <label className="text-zinc-400 block mb-1">Số điện thoại di động *</label>
                <input required value={phone} onChange={(e) => setPhone(e.target.value)} placeholder="0909 888 999" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white focus:outline-none focus:border-[#D4AF37]" />
              </div>
            </div>
            <div>
              <label className="text-zinc-400 block mb-1">Địa chỉ Email *</label>
              <input type="email" required value={email} onChange={(e) => setEmail(e.target.value)} placeholder="vip.client@domain.vn" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white focus:outline-none focus:border-[#D4AF37]" />
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="text-zinc-400 block mb-1">Khu vực</label>
                <select value={city} onChange={(e) => setCity(e.target.value)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white">
                  <option>TP. Hồ Chí Minh</option>
                  <option>Hà Nội</option>
                  <option>Đà Nẵng</option>
                  <option>Tỉnh / Thành khác</option>
                </select>
              </div>
              <div>
                <label className="text-zinc-400 block mb-1">Dòng xe quan tâm</label>
                <select value={preferredFuel} onChange={(e) => setPreferredFuel(e.target.value)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white">
                  <option value="EV">Thuần Điện (EV)</option>
                  <option value="Hybrid">Xăng Lai Điện (Hybrid PHEV)</option>
                  <option value="Petrol">Động cơ Xăng Hiệu năng cao</option>
                </select>
              </div>
            </div>
            <div>
              <label className="text-zinc-400 block mb-1">Thiết lập Mật khẩu *</label>
              <input type="password" required minLength={6} value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Tối thiểu 6 ký tự" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white focus:outline-none focus:border-[#D4AF37]" />
            </div>
            {error && <div className="p-2.5 rounded-xl bg-rose-500/15 border border-rose-500/30 text-rose-300">{error}</div>}
            <button type="submit" disabled={loading} className="w-full py-3 rounded-xl gold-gradient text-zinc-950 font-extrabold flex items-center justify-center gap-1.5 cursor-pointer">
              <UserPlus className="w-4 h-4" /> {loading ? 'Đang khởi tạo hồ sơ...' : 'Khởi tạo Tài khoản Thành viên (+500 Điểm thưởng)'}
            </button>
            <div className="text-center pt-1">
              <button type="button" onClick={() => setIsRegister(false)} className="text-[#E5C78E] hover:underline font-semibold cursor-pointer">
                Đã có tài khoản? Quay lại Đăng nhập
              </button>
            </div>
          </form>
        ) : (
          <form onSubmit={handleLogin} className="space-y-3.5 text-xs">
            <div>
              <label className="text-zinc-400 block mb-1">
                {accountType === 'customer' ? 'Email Thành viên' : 'Email Doanh nghiệp (@autoverse.vn)'}
              </label>
              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder={accountType === 'customer' ? 'nhap.email@khachhang.vn' : 'chucdanh@autoverse.vn'}
                className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white focus:outline-none focus:border-[#D4AF37]"
              />
            </div>
            <div>
              <label className="text-zinc-400 block mb-1">Mật khẩu Xác thực</label>
              <input
                type="password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white focus:outline-none focus:border-[#D4AF37]"
              />
            </div>
            {error && <div className="p-2.5 rounded-xl bg-rose-500/15 border border-rose-500/30 text-rose-300">{error}</div>}
            <button type="submit" disabled={loading} className="w-full py-3 rounded-xl gold-gradient text-zinc-950 font-extrabold cursor-pointer hover:brightness-105 transition">
              {loading ? 'Đang xác thực bảo mật JWT...' : accountType === 'customer' ? 'Đăng nhập vào My AutoVerse' : 'Đăng nhập Hệ thống Điều hành DMS'}
            </button>

            {accountType === 'customer' && (
              <div className="text-center pt-1">
                <button type="button" onClick={() => setIsRegister(true)} className="text-[#E5C78E] hover:underline font-semibold cursor-pointer">
                  Chưa có AutoVerse ID? Đăng ký Thành viên mới
                </button>
              </div>
            )}
          </form>
        )}

        {/* Discreet Role-Based Evaluation Switcher (Tài khoản Phân quyền Nhân viên & Admin rõ ràng) */}
        <div className="pt-3 border-t border-white/10">
          <button
            type="button"
            onClick={() => setShowRoleDirectory((s) => !s)}
            className="w-full flex items-center justify-between text-[11px] text-zinc-400 hover:text-zinc-200 font-semibold cursor-pointer"
          >
            <span className="flex items-center gap-1.5">
              <Lock className="w-3.5 h-3.5 text-[#D4AF37]" /> Danh mục Tài khoản Phân quyền Hệ thống (Admin, Nhân sự &amp; VIP)
            </span>
            {showRoleDirectory ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
          </button>

          {showRoleDirectory && (
            <div className="mt-3 space-y-1.5 max-h-56 overflow-y-auto pr-1">
              {CORPORATE_ROLES_DIRECTORY.map((acc) => (
                <button
                  key={acc.email}
                  type="button"
                  onClick={() => handleLogin(undefined, { email: acc.email, type: acc.type })}
                  className="w-full p-2.5 rounded-xl bg-zinc-950 hover:bg-zinc-900 border border-white/10 hover:border-[#D4AF37]/45 text-left transition cursor-pointer flex items-center justify-between gap-3"
                >
                  <div className="min-w-0">
                    <div className="text-xs font-bold text-white flex items-center gap-2">
                      <span>{acc.role}</span>
                      <span className="text-[10px] font-mono text-[#D4AF37]">{acc.email}</span>
                    </div>
                    <div className="text-[10px] text-zinc-400 truncate mt-0.5">{acc.scope}</div>
                  </div>
                  <span className="shrink-0 px-2.5 py-1 rounded-lg bg-white/[0.06] text-[10px] font-bold text-[#F3D9A4]">
                    Chuyển vai trò →
                  </span>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export const CustomerGaragePage: React.FC<{ user: AuthUser; refreshTrigger: number; onBackToShowroom: () => void }> = ({
  user, refreshTrigger, onBackToShowroom,
}) => {
  const [orders, setOrders] = useState<any[]>([]);
  const [testDrives, setTestDrives] = useState<any[]>([]);
  const [services, setServices] = useState<any[]>([]);
  const [tradeMake, setTradeMake] = useState('Mercedes-Benz');
  const [tradeModel, setTradeModel] = useState('GLC 300 4MATIC');
  const [tradeYear, setTradeYear] = useState(2022);
  const [tradeKm, setTradeKm] = useState(25000);
  const [tradeGrade, setTradeGrade] = useState<'Excellent' | 'Good' | 'Fair'>('Excellent');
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
      body: JSON.stringify({
        currentVehicleMake: tradeMake,
        currentVehicleModel: tradeModel,
        manufactureYear: tradeYear,
        odometerKm: tradeKm,
        conditionGrade: tradeGrade,
        targetModelId: 1,
      }),
    });
    setTradeResult(res);
  };

  return (
    <div className="max-w-7xl mx-auto px-6 py-10 space-y-8">
      <div className="flex items-center justify-between">
        <button onClick={onBackToShowroom} className="text-xs font-semibold text-zinc-400 hover:text-white inline-flex items-center gap-1.5 cursor-pointer">
          <ArrowLeft className="w-4 h-4" /> Quay lại Showroom Trưng bày
        </button>
      </div>

      <div className="luxury-card rounded-3xl p-7 flex flex-wrap items-center justify-between gap-4 border-[#D4AF37]/30">
        <div>
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[#D4AF37]/15 border border-[#D4AF37]/35 text-[#F3D9A4] text-[11px] font-bold uppercase tracking-wider">
            <Award className="w-3.5 h-3.5" /> Hạng Thẻ {user.vipTier || 'Platinum'} VIP • Mã KH: {user.code}
          </span>
          <h2 className="font-display text-2xl lg:text-3xl font-extrabold text-white mt-2">My AutoVerse Garage — {user.fullName}</h2>
          <p className="text-xs text-zinc-400 mt-1">Hồ sơ của quý khách được bảo vệ và ưu tiên xử lý tự động theo cam kết SLA dành cho thành viên VIP.</p>
        </div>
        <div className="px-6 py-4 rounded-2xl bg-zinc-950 border border-white/10 text-right">
          <div className="text-[11px] uppercase tracking-wider text-zinc-400">Điểm Đặc quyền Tích lũy</div>
          <div className="font-display text-2xl font-extrabold text-[#F3D9A4] mt-0.5">{user.loyaltyPoints.toLocaleString()} điểm</div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-8 space-y-6">
          <div className="luxury-card rounded-3xl p-6 space-y-4">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><Car className="w-4 h-4 text-[#D4AF37]" /> Hợp đồng Đặt cọc &amp; Sở hữu Xe (Theo số khung VIN)</h3>
            {orders.length === 0 ? <p className="text-xs text-zinc-500">Quý khách chưa có đơn đặt giữ số khung VIN nào.</p> : orders.map((o) => (
              <div key={o.orderId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex flex-wrap items-center justify-between gap-3 text-xs">
                <div className="flex items-center gap-3.5">
                  <img src={o.imageUrl} alt={o.modelName} className="w-24 h-16 object-cover rounded-xl border border-white/10" />
                  <div>
                    <div className="font-mono text-[#E2C08D] font-bold">{o.orderCode} • VIN: {o.vinNumber}</div>
                    <div className="font-bold text-white text-sm mt-0.5">{o.modelName} ({o.fuelType})</div>
                    <div className="text-zinc-400 mt-0.5">Cố vấn phụ trách: <strong className="text-zinc-200">{o.salesName}</strong> • {o.paymentType === 'Installment' ? `Trả góp ${o.loanTermMonths} tháng (${formatVnd(o.monthlyInstallment)}/tháng)` : 'Thanh toán trả thẳng'}</div>
                  </div>
                </div>
                <div className="text-right">
                  <span className="px-2.5 py-1 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-emerald-300 font-bold text-[11px]">{o.status}</span>
                  <div className="font-extrabold text-white text-sm mt-1.5">{formatVnd(o.totalOnRoadPrice)}</div>
                </div>
              </div>
            ))}
          </div>

          <div className="luxury-card rounded-3xl p-6 space-y-4">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><QrCode className="w-4 h-4 text-emerald-400" /> Thẻ Ra vào &amp; Lái thử VIP (QR Digital Pass)</h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {testDrives.map((t) => (
                <div key={t.bookingId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex items-center justify-between gap-3 text-xs">
                  <div className="space-y-1">
                    <div className="font-mono text-[#E5C78E] font-bold">{t.qrCodeToken}</div>
                    <div className="font-bold text-white">{t.modelName}</div>
                    <div className="text-zinc-400">{t.showroomName}</div>
                    <div className="text-zinc-500">{new Date(t.scheduledAt).toLocaleString('vi-VN')} • {t.status}</div>
                  </div>
                  <div className="bg-white p-1.5 rounded-xl shrink-0"><QRCodeSVG value={t.qrCodeToken} size={66} /></div>
                </div>
              ))}
            </div>
          </div>

          <div className="luxury-card rounded-3xl p-6 space-y-4">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><Wrench className="w-4 h-4 text-cyan-400" /> Hồ sơ Bảo dưỡng Xưởng 5S &amp; Chẩn đoán Pin Cao áp</h3>
            {services.map((s) => (
              <div key={s.serviceId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex justify-between items-center text-xs">
                <div>
                  <div className="font-bold text-white">{s.serviceCode} — {s.vehicleName} ({s.plateOrVin})</div>
                  <div className="text-zinc-400 mt-0.5">{s.serviceType} {s.batteryHealthSoH && <span className="text-emerald-400 font-bold">• Sức khỏe Pin SoH: {s.batteryHealthSoH}%</span>}</div>
                </div>
                <div className="text-right">
                  <span className="px-2.5 py-0.5 rounded-full bg-white/10 text-zinc-200 font-bold text-[11px]">{s.status}</span>
                  <div className="text-[#F3D9A4] font-bold mt-1">{formatVnd(s.totalCost)}</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-4 space-y-4">
          <form onSubmit={submitTradeIn} className="luxury-card rounded-3xl p-6 space-y-3.5 text-xs">
            <h3 className="font-display font-bold text-white text-base flex items-center gap-2"><RefreshCw className="w-4 h-4 text-[#D4AF37]" /> Chương trình Thu cũ Đổi mới Chính hãng</h3>
            <p className="text-zinc-400 leading-relaxed">Hệ thống thẩm định thông minh ước tính giá trị thu mua xe hiện tại và tự động đẩy hồ sơ vào hàng đợi ưu tiên để đối trừ trực tiếp khi nâng cấp xe mới.</p>
            <div>
              <label className="text-zinc-400 block mb-1">Thương hiệu xe hiện tại</label>
              <input required value={tradeMake} onChange={(e) => setTradeMake(e.target.value)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
            </div>
            <div>
              <label className="text-zinc-400 block mb-1">Phiên bản / Dòng xe</label>
              <input required value={tradeModel} onChange={(e) => setTradeModel(e.target.value)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
            </div>
            <div className="grid grid-cols-2 gap-2.5">
              <div>
                <label className="text-zinc-400 block mb-1">Năm sản xuất</label>
                <input type="number" value={tradeYear} onChange={(e) => setTradeYear(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
              </div>
              <div>
                <label className="text-zinc-400 block mb-1">Số ODO (km)</label>
                <input type="number" value={tradeKm} onChange={(e) => setTradeKm(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
              </div>
            </div>
            <div>
              <label className="text-zinc-400 block mb-1">Tình trạng vận hành</label>
              <select value={tradeGrade} onChange={(e) => setTradeGrade(e.target.value as any)} className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white">
                <option value="Excellent">Xuất sắc — Bảo dưỡng hãng đầy đủ</option>
                <option value="Good">Tốt — Vận hành nguyên bản</option>
                <option value="Fair">Tiêu chuẩn — Hao mòn theo thời gian</option>
              </select>
            </div>
            <button type="submit" className="w-full py-3 rounded-xl gold-gradient text-zinc-950 font-extrabold cursor-pointer">
              Nhận Định giá Thu cũ &amp; Gửi Thẩm định
            </button>
            {tradeResult && (
              <div className="p-4 rounded-2xl bg-emerald-500/12 border border-emerald-500/35 text-emerald-200 space-y-1">
                <div className="flex items-center gap-1.5 font-bold"><CheckCircle2 className="w-4 h-4" /> Mã hồ sơ: {tradeResult.requestCode}</div>
                <div className="text-base font-extrabold text-white">Định giá đề xuất: {formatVnd(tradeResult.estimatedValue)}</div>
                <div className="text-[11px] text-zinc-300">Hồ sơ đã được đưa vào Hàng đợi Auto-Ưu tiên để Chuyên viên thẩm định xác nhận.</div>
              </div>
            )}
          </form>
        </div>
      </div>
    </div>
  );
};
