import React, { useState } from 'react';
import { Building2, ShieldCheck, Users, Sparkles, Globe, KeyRound, ArrowRight } from 'lucide-react';
import { apiFetch } from '../api';
import type { AuthUser } from '../types';
import { dict, type Lang } from '../i18n';

interface Props {
  lang: Lang;
  setLang: (l: Lang) => void;
  onLoginSuccess: (user: AuthUser) => void;
}

const DEMO_ACCOUNTS = [
  { label: 'Admin (Toàn quyền + RBAC)', email: 'admin@nexspace.vn', type: 'staff' as const, color: 'bg-indigo-600/20 text-indigo-300 border-indigo-500/40' },
  { label: 'Lễ tân & POS', email: 'reception@nexspace.vn', type: 'staff' as const, color: 'bg-cyan-600/20 text-cyan-300 border-cyan-500/40' },
  { label: 'Kỹ thuật viên', email: 'tech@nexspace.vn', type: 'staff' as const, color: 'bg-amber-600/20 text-amber-300 border-amber-500/40' },
  { label: 'Kế toán & Lương', email: 'accountant@nexspace.vn', type: 'staff' as const, color: 'bg-emerald-600/20 text-emerald-300 border-emerald-500/40' },
  { label: 'Khách VIP (18.5h Credit)', email: 'member@nexspace.vn', type: 'member' as const, color: 'bg-fuchsia-600/20 text-fuchsia-300 border-fuchsia-500/40' },
];

export const LoginView: React.FC<Props> = ({ lang, setLang, onLoginSuccess }) => {
  const t = dict[lang];
  const [mode, setMode] = useState<'login' | 'register'>('login');
  const [accountType, setAccountType] = useState<'staff' | 'member'>('staff');
  const [email, setEmail] = useState('admin@nexspace.vn');
  const [password, setPassword] = useState('123456');
  const [fullName, setFullName] = useState('');
  const [phone, setPhone] = useState('');
  const [companyName, setCompanyName] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e?: React.FormEvent, override?: { email: string; type: 'staff' | 'member' }) => {
    e?.preventDefault();
    setError('');
    setLoading(true);
    try {
      const data = await apiFetch<AuthUser>('/api/auth/login', {
        method: 'POST',
        body: JSON.stringify({
          email: override ? override.email : email,
          password: override ? '123456' : password,
          accountType: override ? override.type : accountType,
        }),
      });
      onLoginSuccess(data);
    } catch (err: any) {
      setError(err.message || 'Đăng nhập thất bại.');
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
        body: JSON.stringify({ fullName, email, phone, password, companyName, gender: 'Nam' }),
      });
      onLoginSuccess(data);
    } catch (err: any) {
      setError(err.message || 'Đăng ký thất bại.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 flex flex-col lg:flex-row">
      {/* Left Hero Panel */}
      <div className="lg:w-1/2 relative overflow-hidden bg-gradient-to-br from-indigo-950 via-slate-900 to-cyan-950 p-8 lg:p-14 flex flex-col justify-between border-b lg:border-b-0 lg:border-r border-slate-800">
        <div className="absolute -top-24 -left-24 w-96 h-96 bg-indigo-500/20 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 right-0 w-96 h-96 bg-cyan-500/15 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-11 h-11 rounded-2xl bg-gradient-to-tr from-indigo-500 to-cyan-400 flex items-center justify-center shadow-lg shadow-indigo-500/30">
              <Building2 className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-xl font-extrabold tracking-tight text-white">NexSpace Hub</h1>
              <p className="text-xs text-cyan-300 font-medium">Enterprise v2.0 • .NET + SQL Server</p>
            </div>
          </div>

          <button
            onClick={() => setLang(lang === 'vi' ? 'en' : 'vi')}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-800/80 border border-slate-700 text-xs font-semibold text-slate-200 hover:bg-slate-700 transition cursor-pointer"
          >
            <Globe className="w-3.5 h-3.5 text-cyan-400" />
            {lang === 'vi' ? 'Tiếng Việt' : 'English'}
          </button>
        </div>

        <div className="relative z-10 my-10">
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-semibold mb-4">
            <Sparkles className="w-3.5 h-3.5" /> Interactive 2D Floorplan • SignalR • QR Pass • RBAC
          </span>
          <h2 className="text-3xl lg:text-4xl font-extrabold text-white leading-tight mb-4">
            {t.brandSubtitle}
          </h2>
          <p className="text-slate-300 text-sm lg:text-base leading-relaxed max-w-xl">
            Nền tảng quản trị tổ hợp Coworking Space & Sự kiện thế hệ mới: đặt chỗ trực quan trên bản đồ 2D chống trùng lịch thời gian thực, check-in bằng mã QR tự tính phí quá giờ (Overtime), Ví Credit giờ họp, POS Pantry, Chấm công – Tính lương và Ma trận phân quyền động.
          </p>

          <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 mt-8">
            {[
              { title: '21 Bảng SQL 3NF', desc: 'SQL Server Express' },
              { title: '2 Phân hệ Độc lập', desc: 'Nhân viên & Khách hàng' },
              { title: 'Realtime SignalR', desc: 'Cập nhật tức thì 2D' },
            ].map((item) => (
              <div key={item.title} className="p-3.5 rounded-2xl bg-slate-900/60 border border-slate-800/80 backdrop-blur">
                <div className="text-sm font-bold text-white">{item.title}</div>
                <div className="text-xs text-slate-400 mt-0.5">{item.desc}</div>
              </div>
            ))}
          </div>
        </div>

        <div className="relative z-10 text-xs text-slate-400">
          Đồ án Phân tích Thiết kế Hệ thống Thông tin • Kiến trúc 3-Layer + UML 2.0 + ERD
        </div>
      </div>

      {/* Right Auth Panel */}
      <div className="lg:w-1/2 flex items-center justify-center p-6 lg:p-12">
        <div className="w-full max-w-md space-y-6">
          <div className="flex bg-slate-900 p-1 rounded-2xl border border-slate-800">
            <button
              onClick={() => { setMode('login'); setError(''); }}
              className={`flex-1 py-2.5 text-sm font-semibold rounded-xl transition cursor-pointer ${
                mode === 'login' ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-600/30' : 'text-slate-400 hover:text-white'
              }`}
            >
              {t.login}
            </button>
            <button
              onClick={() => { setMode('register'); setAccountType('member'); setError(''); }}
              className={`flex-1 py-2.5 text-sm font-semibold rounded-xl transition cursor-pointer ${
                mode === 'register' ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-600/30' : 'text-slate-400 hover:text-white'
              }`}
            >
              {t.register}
            </button>
          </div>

          {mode === 'login' ? (
            <form onSubmit={handleLogin} className="bg-slate-900/70 border border-slate-800 rounded-3xl p-6 space-y-4 shadow-2xl">
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => { setAccountType('staff'); setEmail('admin@nexspace.vn'); }}
                  className={`flex items-center justify-center gap-2 py-2.5 px-3 rounded-xl border text-xs font-semibold transition cursor-pointer ${
                    accountType === 'staff'
                      ? 'bg-indigo-500/20 border-indigo-500 text-indigo-300'
                      : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <ShieldCheck className="w-4 h-4" />
                  {t.staffPortal}
                </button>
                <button
                  type="button"
                  onClick={() => { setAccountType('member'); setEmail('member@nexspace.vn'); }}
                  className={`flex items-center justify-center gap-2 py-2.5 px-3 rounded-xl border text-xs font-semibold transition cursor-pointer ${
                    accountType === 'member'
                      ? 'bg-cyan-500/20 border-cyan-500 text-cyan-300'
                      : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:text-slate-200'
                  }`}
                >
                  <Users className="w-4 h-4" />
                  {t.customerPortal}
                </button>
              </div>

              <div>
                <label className="block text-xs font-medium text-slate-400 mb-1.5">{t.email}</label>
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="w-full px-4 py-2.5 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white focus:outline-none focus:border-indigo-500"
                />
              </div>

              <div>
                <label className="block text-xs font-medium text-slate-400 mb-1.5">{t.password}</label>
                <input
                  type="password"
                  required
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="w-full px-4 py-2.5 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white focus:outline-none focus:border-indigo-500"
                />
              </div>

              {error && (
                <div className="p-3 rounded-xl bg-rose-500/15 border border-rose-500/40 text-rose-300 text-xs">
                  {error}
                </div>
              )}

              <button
                type="submit"
                disabled={loading}
                className="w-full py-3 rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-600 hover:from-indigo-500 hover:to-cyan-500 text-white font-semibold text-sm flex items-center justify-center gap-2 shadow-lg shadow-indigo-600/25 transition cursor-pointer disabled:opacity-60"
              >
                <KeyRound className="w-4 h-4" />
                {loading ? 'Đang xác thực...' : t.login}
                <ArrowRight className="w-4 h-4" />
              </button>
            </form>
          ) : (
            <form onSubmit={handleRegister} className="bg-slate-900/70 border border-slate-800 rounded-3xl p-6 space-y-3.5 shadow-2xl">
              <div className="text-xs text-cyan-300 bg-cyan-500/10 border border-cyan-500/30 rounded-xl p-2.5">
                Tặng ngay <strong>2.0 giờ Credit phòng họp</strong> khi đăng ký thành viên mới!
              </div>
              <div>
                <label className="block text-xs font-medium text-slate-400 mb-1">{t.fullName}</label>
                <input required value={fullName} onChange={(e) => setFullName(e.target.value)} placeholder="Nguyễn Văn A" className="w-full px-3.5 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white" />
              </div>
              <div className="grid grid-cols-2 gap-2.5">
                <div>
                  <label className="block text-xs font-medium text-slate-400 mb-1">{t.email}</label>
                  <input type="email" required value={email} onChange={(e) => setEmail(e.target.value)} placeholder="email@domain.vn" className="w-full px-3.5 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white" />
                </div>
                <div>
                  <label className="block text-xs font-medium text-slate-400 mb-1">{t.phone}</label>
                  <input required value={phone} onChange={(e) => setPhone(e.target.value)} placeholder="0909xxxxxx" className="w-full px-3.5 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white" />
                </div>
              </div>
              <div className="grid grid-cols-2 gap-2.5">
                <div>
                  <label className="block text-xs font-medium text-slate-400 mb-1">{t.company}</label>
                  <input value={companyName} onChange={(e) => setCompanyName(e.target.value)} placeholder="Startup / Freelance" className="w-full px-3.5 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white" />
                </div>
                <div>
                  <label className="block text-xs font-medium text-slate-400 mb-1">{t.password}</label>
                  <input type="password" required minLength={6} value={password} onChange={(e) => setPassword(e.target.value)} className="w-full px-3.5 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white" />
                </div>
              </div>
              {error && <div className="p-2.5 rounded-xl bg-rose-500/15 border border-rose-500/40 text-rose-300 text-xs">{error}</div>}
              <button type="submit" disabled={loading} className="w-full py-3 rounded-xl bg-gradient-to-r from-cyan-600 to-indigo-600 text-white font-semibold text-sm cursor-pointer">
                {loading ? 'Đang tạo tài khoản...' : t.register}
              </button>
            </form>
          )}

          {/* One-click Demo Logins */}
          <div className="bg-slate-900/50 border border-slate-800/80 rounded-2xl p-4">
            <div className="text-xs font-semibold text-slate-400 mb-2.5">{t.quickDemo}</div>
            <div className="flex flex-wrap gap-2">
              {DEMO_ACCOUNTS.map((acc) => (
                <button
                  key={acc.email}
                  type="button"
                  disabled={loading}
                  onClick={() => handleLogin(undefined, { email: acc.email, type: acc.type })}
                  className={`px-3 py-1.5 rounded-xl border text-xs font-medium hover:brightness-125 transition cursor-pointer ${acc.color}`}
                >
                  {acc.label}
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
