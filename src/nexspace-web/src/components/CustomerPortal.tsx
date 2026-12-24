import React, { useEffect, useState, useCallback } from 'react';
import { QRCodeSVG } from 'qrcode.react';
import { Building2, Map, QrCode, Gift, LogOut, Globe, Coins, Award, KeyRound, X, CheckCircle2 } from 'lucide-react';
import { apiFetch } from '../api';
import type { AuthUser } from '../types';
import { dict, formatVnd, type Lang } from '../i18n';
import { Floorplan2D } from './Floorplan2D';

interface Props {
  user: AuthUser;
  lang: Lang;
  setLang: (l: Lang) => void;
  refreshTrigger: number;
  onLogout: () => void;
  onProfileRefresh: () => void;
}

export const CustomerPortal: React.FC<Props> = ({ user, lang, setLang, refreshTrigger, onLogout, onProfileRefresh }) => {
  const t = dict[lang];
  const [tab, setTab] = useState<'floorplan' | 'bookings' | 'perks'>('floorplan');
  const [bookings, setBookings] = useState<any[]>([]);
  const [tiers, setTiers] = useState<any[]>([]);
  const [promos, setPromos] = useState<any[]>([]);
  const [qrModal, setQrModal] = useState<any | null>(null);
  const [pwModal, setPwModal] = useState(false);
  const [curPw, setCurPw] = useState('');
  const [newPw, setNewPw] = useState('');
  const [pwMsg, setPwMsg] = useState('');

  const loadData = useCallback(async () => {
    try {
      const [bks, trs, prs] = await Promise.all([
        apiFetch('/api/bookings?mineOnly=true'),
        apiFetch('/api/members/tiers'),
        apiFetch('/api/members/promotions'),
      ]);
      setBookings(bks);
      setTiers(trs);
      setPromos(prs);
    } catch (e) {
      console.error(e);
    }
  }, []);

  useEffect(() => {
    loadData();
  }, [loadData, refreshTrigger]);

  const handleCancel = async (id: number) => {
    if (!confirm('Bạn có chắc muốn hủy đơn đặt chỗ này? (Credit đã dùng sẽ được hoàn lại)')) return;
    await apiFetch(`/api/bookings/${id}/cancel`, { method: 'POST' });
    loadData();
    onProfileRefresh();
  };

  const handleChangePw = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await apiFetch('/api/auth/change-password', {
        method: 'POST',
        body: JSON.stringify({ currentPassword: curPw, newPassword: newPw }),
      });
      setPwMsg(res.message);
      setCurPw('');
      setNewPw('');
    } catch (err: any) {
      setPwMsg(err.message);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      {/* Top Navbar */}
      <header className="sticky top-0 z-30 bg-slate-900/90 backdrop-blur border-b border-slate-800 px-4 lg:px-8 py-3">
        <div className="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-cyan-500 to-indigo-500 flex items-center justify-center">
              <Building2 className="w-5 h-5 text-white" />
            </div>
            <div>
              <div className="font-extrabold text-white leading-none">NexSpace Member</div>
              <div className="text-[11px] text-cyan-400 mt-0.5">{t.customerPortal}</div>
            </div>
          </div>

          <div className="flex items-center gap-2">
            <button onClick={() => setTab('floorplan')} className={`px-3.5 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 cursor-pointer ${tab === 'floorplan' ? 'bg-indigo-600 text-white' : 'text-slate-300 hover:bg-slate-800'}`}>
              <Map className="w-4 h-4" /> {t.floorplan}
            </button>
            <button onClick={() => setTab('bookings')} className={`px-3.5 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 cursor-pointer ${tab === 'bookings' ? 'bg-indigo-600 text-white' : 'text-slate-300 hover:bg-slate-800'}`}>
              <QrCode className="w-4 h-4" /> {t.myBookings}
            </button>
            <button onClick={() => setTab('perks')} className={`px-3.5 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 cursor-pointer ${tab === 'perks' ? 'bg-indigo-600 text-white' : 'text-slate-300 hover:bg-slate-800'}`}>
              <Gift className="w-4 h-4" /> {t.perks}
            </button>
          </div>

          <div className="flex items-center gap-2">
            <button onClick={() => setLang(lang === 'vi' ? 'en' : 'vi')} className="px-2.5 py-1.5 rounded-xl bg-slate-800 text-xs font-semibold text-slate-200 flex items-center gap-1 cursor-pointer">
              <Globe className="w-3.5 h-3.5 text-cyan-400" /> {lang.toUpperCase()}
            </button>
            <button onClick={() => { setPwModal(true); setPwMsg(''); }} className="p-2 rounded-xl bg-slate-800 text-slate-300 hover:text-white cursor-pointer" title={t.changePassword}>
              <KeyRound className="w-4 h-4" />
            </button>
            <button onClick={onLogout} className="px-3 py-1.5 rounded-xl bg-rose-500/15 border border-rose-500/30 text-rose-300 text-xs font-semibold flex items-center gap-1 hover:bg-rose-500/25 cursor-pointer">
              <LogOut className="w-3.5 h-3.5" /> {t.logout}
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto p-4 lg:p-8 space-y-6">
        {/* Member VIP Banner */}
        <div className="bg-gradient-to-r from-indigo-900/60 via-slate-900 to-cyan-900/50 border border-indigo-500/30 rounded-3xl p-5 flex flex-wrap items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-0.5 rounded-full bg-amber-500/20 border border-amber-400/40 text-amber-300 text-xs font-bold flex items-center gap-1">
                <Award className="w-3.5 h-3.5" /> {user.tierName || 'Starter'}
              </span>
              <span className="text-xs text-slate-400 font-mono">{user.code}</span>
            </div>
            <h2 className="text-2xl font-extrabold text-white mt-1">Xin chào, {user.fullName}!</h2>
          </div>

          <div className="flex items-center gap-4">
            <div className="px-4 py-2.5 rounded-2xl bg-slate-950/70 border border-slate-800 text-right">
              <div className="text-[11px] text-slate-400">Điểm tích lũy</div>
              <div className="text-xl font-extrabold text-amber-400">{user.points.toLocaleString()} pts</div>
            </div>
            <div className="px-4 py-2.5 rounded-2xl bg-slate-950/70 border border-slate-800 text-right">
              <div className="text-[11px] text-slate-400 flex items-center justify-end gap-1"><Coins className="w-3 h-3 text-cyan-400" /> Ví Credit giờ họp</div>
              <div className="text-xl font-extrabold text-cyan-400">{user.creditHoursBalance} giờ</div>
            </div>
          </div>
        </div>

        {tab === 'floorplan' && (
          <Floorplan2D user={user} lang={lang} refreshTrigger={refreshTrigger} onBooked={() => { loadData(); onProfileRefresh(); }} />
        )}

        {tab === 'bookings' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {bookings.map((b) => (
              <div key={b.bookingId} className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 flex items-center justify-between gap-4">
                <div className="space-y-1 text-xs">
                  <div className="flex items-center gap-2">
                    <span className="font-mono font-bold text-cyan-400">{b.bookingCode}</span>
                    <span className="px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-semibold">{b.status}</span>
                  </div>
                  <div className="text-base font-bold text-white">{b.space.spaceCode} — {b.space.name}</div>
                  <div className="text-slate-400">
                    {new Date(b.startTime).toLocaleString('vi-VN')} → {new Date(b.endTime).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })}
                  </div>
                  <div className="text-emerald-400 font-bold text-sm">
                    {formatVnd(b.totalAmount)} {b.creditsUsed > 0 && <span className="text-xs text-cyan-300">(Đã dùng {b.creditsUsed}h Credit)</span>}
                  </div>
                  {b.status === 'Confirmed' && (
                    <button onClick={() => handleCancel(b.bookingId)} className="mt-1 text-rose-400 hover:underline font-semibold cursor-pointer">
                      Hủy đơn & hoàn Credit
                    </button>
                  )}
                </div>
                <button onClick={() => setQrModal(b)} className="bg-white p-2 rounded-xl hover:scale-105 transition cursor-pointer" title="Phóng to QR Pass">
                  <QRCodeSVG value={b.qrToken} size={74} />
                </button>
              </div>
            ))}
          </div>
        )}

        {tab === 'perks' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {tiers.map((tr) => (
                <div key={tr.tierId} className="bg-slate-900/80 border border-slate-800 rounded-2xl p-5 space-y-2">
                  <div className="text-sm font-extrabold" style={{ color: tr.badgeColor }}>{tr.name}</div>
                  <div className="text-xs text-slate-400">Mốc điểm: <strong className="text-white">{tr.minPoints.toLocaleString()} pts</strong></div>
                  <div className="text-2xl font-extrabold text-emerald-400">Giảm {tr.discountPercent}%</div>
                  <div className="text-xs text-cyan-300">Tặng {tr.monthlyFreeCredits} giờ Credit / tháng</div>
                  <p className="text-xs text-slate-400 pt-1">{tr.description}</p>
                </div>
              ))}
            </div>

            <div>
              <h3 className="text-sm font-bold text-white mb-3">Mã Khuyến mãi đang hoạt động</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {promos.filter((p) => p.isActive).map((p) => (
                  <div key={p.promotionId} className="bg-slate-900 border border-indigo-500/30 rounded-2xl p-4 space-y-1.5">
                    <div className="flex items-center justify-between">
                      <code className="px-2.5 py-1 rounded-lg bg-indigo-500/20 text-indigo-300 font-bold text-xs">{p.code}</code>
                      <span className="text-emerald-400 font-extrabold text-sm">-{p.discountPercent}%</span>
                    </div>
                    <div className="font-bold text-white text-sm">{p.title}</div>
                    <p className="text-xs text-slate-400">{p.description}</p>
                    <div className="text-[11px] text-slate-500">Yêu cầu: {p.minTierName}</div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </main>

      {qrModal && (
        <div className="fixed inset-0 z-50 bg-black/75 flex items-center justify-center p-4" onClick={() => setQrModal(null)}>
          <div className="bg-slate-900 border border-slate-700 rounded-3xl p-6 max-w-xs w-full text-center space-y-3" onClick={(e) => e.stopPropagation()}>
            <h3 className="font-extrabold text-white">QR PASS CHECK-IN</h3>
            <div className="bg-white p-4 rounded-2xl inline-block"><QRCodeSVG value={qrModal.qrToken} size={180} /></div>
            <div className="font-mono text-cyan-400 font-bold">{qrModal.qrToken}</div>
            <div className="text-xs text-slate-300">{qrModal.space.name} • {qrModal.bookingCode}</div>
            <button onClick={() => setQrModal(null)} className="w-full py-2 rounded-xl bg-indigo-600 text-white text-xs font-bold cursor-pointer">Đóng</button>
          </div>
        </div>
      )}

      {pwModal && (
        <div className="fixed inset-0 z-50 bg-black/75 flex items-center justify-center p-4">
          <form onSubmit={handleChangePw} className="bg-slate-900 border border-slate-700 rounded-3xl p-6 max-w-sm w-full space-y-3 relative">
            <button type="button" onClick={() => setPwModal(false)} className="absolute top-4 right-4 text-slate-400 cursor-pointer"><X className="w-5 h-5" /></button>
            <h3 className="font-bold text-white text-base">{t.changePassword}</h3>
            <input type="password" required placeholder="Mật khẩu hiện tại" value={curPw} onChange={(e) => setCurPw(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white" />
            <input type="password" required minLength={6} placeholder="Mật khẩu mới (>= 6 ký tự)" value={newPw} onChange={(e) => setNewPw(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white" />
            {pwMsg && <div className="text-xs text-cyan-300 flex items-center gap-1"><CheckCircle2 className="w-3.5 h-3.5" /> {pwMsg}</div>}
            <button type="submit" className="w-full py-2.5 rounded-xl bg-indigo-600 text-white text-xs font-bold cursor-pointer">Cập nhật</button>
          </form>
        </div>
      )}
    </div>
  );
};
