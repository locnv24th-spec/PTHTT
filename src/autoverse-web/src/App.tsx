import { useEffect, useState } from 'react';
import { Sparkles, Smartphone, ShieldCheck, User, LogOut, Radio, Car, QrCode, X } from 'lucide-react';
import { QRCodeSVG } from 'qrcode.react';
import { apiFetch, clearSession, createSyncHub, getUser, saveSession, type AuthUser } from './api';
import { ShowroomPage } from './components/ShowroomPage';
import { AiCopilotWidget } from './components/AiCopilotWidget';
import { AuthModal, CustomerGaragePage } from './components/CustomerGarageModal';
import { EnterpriseErpPortal } from './components/EnterpriseErpPortal';

export default function App() {
  const [user, setUser] = useState<AuthUser | null>(() => getUser());
  const [view, setView] = useState<'showroom' | 'garage' | 'erp'>('showroom');
  const [authOpen, setAuthOpen] = useState(false);
  const [aiOpen, setAiOpen] = useState(false);
  const [mobileQrOpen, setMobileQrOpen] = useState(false);
  const [selectedModelFromAi, setSelectedModelFromAi] = useState<number | null>(null);
  const [refreshTrigger, setRefreshTrigger] = useState(0);
  const [syncEventToast, setSyncEventToast] = useState<string | null>(null);
  const [hubLive, setHubLive] = useState(false);
  const [serverInfo, setServerInfo] = useState<any>(null);

  useEffect(() => {
    apiFetch('/api/enterprise/server-info').then(setServerInfo).catch(() => {});
    let mounted = true;
    const conn = createSyncHub();
    conn.on('DataSynced', (evt: any) => {
      setRefreshTrigger((n) => n + 1);
      setSyncEventToast(`⚡ Đồng bộ Realtime (${evt?.sourcePlatform || 'Server'}): ${evt?.eventType}`);
      setTimeout(() => setSyncEventToast(null), 4000);
    });
    const timer = setTimeout(() => {
      if (mounted) conn.start().then(() => { if (mounted) setHubLive(true); }).catch(() => {});
    }, 120);
    return () => { mounted = false; clearTimeout(timer); conn.stop().catch(() => {}); };
  }, []);

  const handleAuthSuccess = (u: AuthUser) => {
    saveSession(u);
    setUser(u);
    if (u.accountType === 'employee') setView('erp');
  };

  const handleLogout = () => {
    clearSession();
    setUser(null);
    setView('showroom');
  };

  if (view === 'erp' && user?.accountType === 'employee') {
    return (
      <>
        <EnterpriseErpPortal user={user} refreshTrigger={refreshTrigger} onBackToShowroom={() => setView('showroom')} />
        <AiCopilotWidget user={user} open={aiOpen} setOpen={setAiOpen} onSelectVehicleId={(id) => { setView('showroom'); setSelectedModelFromAi(id); }} />
      </>
    );
  }

  return (
    <div className="min-h-screen bg-[#09090B] text-zinc-100">
      {/* Luxury Glass Top Navigation */}
      <header className="sticky top-0 z-40 bg-[#09090B]/85 backdrop-blur-xl border-b border-white/10 no-print">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between gap-4">
          <button onClick={() => setView('showroom')} className="flex items-center gap-2.5 cursor-pointer">
            <div className="w-9 h-9 rounded-xl gold-gradient flex items-center justify-center text-zinc-950 font-black">
              <Car className="w-5 h-5" />
            </div>
            <div className="text-left">
              <div className="font-display font-extrabold text-white tracking-wider leading-none">AUTOVERSE</div>
              <div className="text-[9px] uppercase tracking-[0.22em] text-[#E2C08D] mt-0.5">EV & Luxury Petrol</div>
            </div>
          </button>

          <nav className="hidden md:flex items-center gap-1 text-xs font-semibold">
            <button onClick={() => setView('showroom')} className={`px-3.5 py-2 rounded-xl cursor-pointer ${view === 'showroom' ? 'bg-white/10 text-white' : 'text-zinc-400 hover:text-white'}`}>
              Showroom Xe Điện & Xăng
            </button>
            <button onClick={() => setAiOpen(true)} className="px-3.5 py-2 rounded-xl text-[#F3D9A4] hover:bg-[#E2C08D]/10 flex items-center gap-1.5 cursor-pointer">
              <Sparkles className="w-3.5 h-3.5" /> AI Copilot
            </button>
            <button onClick={() => setMobileQrOpen(true)} className="px-3.5 py-2 rounded-xl text-cyan-300 hover:bg-cyan-500/10 flex items-center gap-1.5 cursor-pointer">
              <Smartphone className="w-3.5 h-3.5" /> Mobile App (Sync)
            </button>
            {user?.accountType === 'customer' && (
              <button onClick={() => setView('garage')} className={`px-3.5 py-2 rounded-xl cursor-pointer ${view === 'garage' ? 'bg-white/10 text-white' : 'text-zinc-400 hover:text-white'}`}>
                Garage & QR của tôi
              </button>
            )}
            <button
              onClick={() => { if (user?.accountType === 'employee') setView('erp'); else setAuthOpen(true); }}
              className="px-3.5 py-2 rounded-xl text-emerald-300 hover:bg-emerald-500/10 flex items-center gap-1.5 cursor-pointer"
            >
              <ShieldCheck className="w-3.5 h-3.5" /> Quản trị ERP
            </button>
          </nav>

          <div className="flex items-center gap-2.5">
            {syncEventToast && (
              <span className="hidden xl:inline-flex px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-500/40 text-emerald-300 text-[11px] font-bold animate-pulse">
                {syncEventToast}
              </span>
            )}
            <span className={`hidden sm:inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold border ${hubLive ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300' : 'bg-zinc-900 border-white/10 text-zinc-500'}`}>
              <Radio className="w-3 h-3" /> {hubLive ? 'LIVE SYNC' : 'OFFLINE'}
            </span>

            {user ? (
              <div className="flex items-center gap-2">
                <button onClick={() => setView(user.accountType === 'employee' ? 'erp' : 'garage')} className="px-3 py-1.5 rounded-xl bg-zinc-900 border border-white/10 text-xs font-bold text-white flex items-center gap-1.5 cursor-pointer">
                  <User className="w-3.5 h-3.5 text-[#E2C08D]" /> {user.fullName}
                </button>
                <button onClick={handleLogout} className="p-2 rounded-xl bg-rose-500/15 text-rose-300 hover:bg-rose-500/25 cursor-pointer" title="Đăng xuất">
                  <LogOut className="w-4 h-4" />
                </button>
              </div>
            ) : (
              <button onClick={() => setAuthOpen(true)} className="px-4 py-2 rounded-xl gold-gradient text-zinc-950 font-extrabold text-xs cursor-pointer">
                Đăng nhập / Demo
              </button>
            )}
          </div>
        </div>
      </header>

      {view === 'showroom' && (
        <ShowroomPage
          user={user}
          refreshTrigger={refreshTrigger}
          selectedModelIdExternal={selectedModelFromAi}
          clearSelectedExternal={() => setSelectedModelFromAi(null)}
          onOpenAuth={() => setAuthOpen(true)}
          onOpenAi={() => setAiOpen(true)}
          onOpenErp={() => { if (user?.accountType === 'employee') setView('erp'); else setAuthOpen(true); }}
        />
      )}

      {view === 'garage' && user?.accountType === 'customer' && (
        <CustomerGaragePage user={user} refreshTrigger={refreshTrigger} />
      )}

      <AuthModal open={authOpen} onClose={() => setAuthOpen(false)} onSuccess={handleAuthSuccess} />
      <AiCopilotWidget user={user} open={aiOpen} setOpen={setAiOpen} onSelectVehicleId={(id) => { setView('showroom'); setSelectedModelFromAi(id); }} />

      {/* Mobile App Sync Modal */}
      {mobileQrOpen && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4" onClick={() => setMobileQrOpen(false)}>
          <div className="bg-[#111114] border border-cyan-500/30 rounded-3xl p-6 max-w-sm w-full text-center space-y-4 relative" onClick={(e) => e.stopPropagation()}>
            <button onClick={() => setMobileQrOpen(false)} className="absolute top-4 right-4 text-zinc-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-cyan-500/15 text-cyan-300 text-xs font-bold">
              <QrCode className="w-3.5 h-3.5" /> AutoVerse Mobile App (PWA Đồng bộ)
            </div>
            <h3 className="font-display text-lg font-extrabold text-white">Mở App Đồng bộ Chung 1 Server</h3>
            <div className="bg-white p-3.5 rounded-2xl inline-block">
              <QRCodeSVG value={serverInfo?.mobileAppUrl || 'http://localhost:5174'} size={160} />
            </div>
            <p className="text-xs text-zinc-400 leading-relaxed">
              Quét bằng điện thoại cùng Wi-Fi (<strong className="text-cyan-300">{serverInfo?.mobileAppUrl || 'http://localhost:5174'}</strong>) hoặc mở trên máy tính. Mọi thao tác <strong>AI Chat, Đặt lái thử QR, Đặt cọc VIN &amp; Bảo dưỡng</strong> đều đồng bộ tức thì với Web Showroom &amp; ERP!
            </p>
            <a href="http://localhost:5174" target="_blank" rel="noreferrer" className="block w-full py-2.5 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-zinc-950 font-extrabold text-xs">
              Mở AutoVerse Mobile App ngay →
            </a>
          </div>
        </div>
      )}
    </div>
  );
}
