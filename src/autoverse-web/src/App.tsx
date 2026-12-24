import { useEffect, useState } from 'react';
import {
  Sparkles, Smartphone, ShieldCheck, User, LogOut, Radio, QrCode, X, PhoneCall, MapPin, Award, Lock, ChevronRight,
} from 'lucide-react';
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
  const [authDefaultTab, setAuthDefaultTab] = useState<'customer' | 'employee'>('customer');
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
      setSyncEventToast(`Đồng bộ Hệ thống (${evt?.sourcePlatform || 'Central'}): ${evt?.eventType}`);
      setTimeout(() => setSyncEventToast(null), 4000);
    });
    const timer = setTimeout(() => {
      if (mounted) conn.start().then(() => { if (mounted) setHubLive(true); }).catch(() => {});
    }, 120);
    return () => { mounted = false; clearTimeout(timer); conn.stop().catch(() => {}); };
  }, []);

  const openAuth = (mode: 'customer' | 'employee' = 'customer') => {
    setAuthDefaultTab(mode);
    setAuthOpen(true);
  };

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
        <EnterpriseErpPortal
          user={user}
          refreshTrigger={refreshTrigger}
          onBackToShowroom={() => setView('showroom')}
          onSwitchAccount={() => openAuth('employee')}
          onLogout={handleLogout}
        />
        <AiCopilotWidget user={user} open={aiOpen} setOpen={setAiOpen} onSelectVehicleId={(id) => { setView('showroom'); setSelectedModelFromAi(id); }} />
        <AuthModal open={authOpen} defaultMode={authDefaultTab} onClose={() => setAuthOpen(false)} onSuccess={handleAuthSuccess} />
      </>
    );
  }

  return (
    <div className="min-h-screen bg-[#060608] text-zinc-100 flex flex-col">
      {/* Executive Top Utility Bar */}
      <div className="bg-[#0B0B0F] border-b border-white/[0.06] text-[11px] text-zinc-400 no-print">
        <div className="max-w-7xl mx-auto px-6 h-9 flex items-center justify-between gap-4">
          <div className="flex items-center gap-5 overflow-x-auto whitespace-nowrap">
            <span className="inline-flex items-center gap-1.5 text-zinc-300 font-medium">
              <MapPin className="w-3 h-3 text-[#D4AF37]" /> Flagship 5S: Quận 1 (TP.HCM) • Tràng Tiền (Hà Nội) • Thủ Đức EV Hub
            </span>
            <span className="hidden md:inline-flex items-center gap-1.5">
              <PhoneCall className="w-3 h-3 text-[#D4AF37]" /> Concierge &amp; Cứu hộ 24/7: <strong className="text-white">1900 888 001</strong>
            </span>
          </div>

          <div className="flex items-center gap-4 shrink-0">
            <button onClick={() => setMobileQrOpen(true)} className="hover:text-white inline-flex items-center gap-1 transition cursor-pointer">
              <Smartphone className="w-3 h-3 text-[#D4AF37]" /> AutoVerse App
            </button>
            <span className="text-zinc-700">|</span>
            {user?.accountType === 'employee' ? (
              <button onClick={() => setView('erp')} className="text-[#E2C08D] hover:text-white font-semibold inline-flex items-center gap-1 cursor-pointer">
                <ShieldCheck className="w-3.5 h-3.5" /> Bàn làm việc Điều hành ({user.roleName})
              </button>
            ) : (
              <button onClick={() => openAuth('employee')} className="hover:text-zinc-200 inline-flex items-center gap-1 transition cursor-pointer">
                <Lock className="w-3 h-3 text-zinc-500" /> Cổng Nội bộ Nhân sự &amp; Quản trị
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Main Architectural Luxury Header */}
      <header className="sticky top-0 z-40 bg-[#060608]/88 backdrop-blur-2xl border-b border-white/[0.08] no-print">
        <div className="max-w-7xl mx-auto px-6 h-[70px] flex items-center justify-between gap-6">
          <button onClick={() => setView('showroom')} className="flex items-center gap-3 cursor-pointer group text-left">
            <div className="w-10 h-10 rounded-xl border border-[#D4AF37]/50 bg-gradient-to-br from-[#1C1914] to-[#09090B] flex items-center justify-center shadow-inner">
              <span className="font-serif-luxury text-xl font-bold text-[#E5C78E] tracking-tighter">AV</span>
            </div>
            <div>
              <div className="font-display font-extrabold text-base text-white tracking-[0.22em] leading-none">AUTOVERSE</div>
              <div className="text-[9px] uppercase tracking-[0.3em] text-[#D4AF37] mt-1 font-medium">Bespoke Mobility Atelier</div>
            </div>
          </button>

          <nav className="hidden lg:flex items-center gap-1 text-xs font-medium tracking-wide">
            <a href="#showroom-gallery" onClick={() => setView('showroom')} className="px-3.5 py-2 rounded-lg text-zinc-300 hover:text-white hover:bg-white/[0.04] transition">
              Bộ sưu tập Xe
            </a>
            <a href="#comparison-matrix" onClick={() => setView('showroom')} className="px-3.5 py-2 rounded-lg text-zinc-300 hover:text-white hover:bg-white/[0.04] transition">
              So sánh Đặc tính
            </a>
            <a href="#tco-analytics" onClick={() => setView('showroom')} className="px-3.5 py-2 rounded-lg text-zinc-300 hover:text-white hover:bg-white/[0.04] transition">
              Tài chính &amp; TCO 5 Năm
            </a>
            <a href="#private-concierge" onClick={() => setView('showroom')} className="px-3.5 py-2 rounded-lg text-zinc-300 hover:text-white hover:bg-white/[0.04] transition">
              Đặt lịch Lái thử Riêng
            </a>
            <a href="#flagship-network" onClick={() => setView('showroom')} className="px-3.5 py-2 rounded-lg text-zinc-300 hover:text-white hover:bg-white/[0.04] transition">
              Trạm sạc 350kW &amp; 5S
            </a>
            <button onClick={() => setAiOpen(true)} className="px-3.5 py-2 rounded-lg text-[#E5C78E] hover:bg-[#D4AF37]/10 flex items-center gap-1.5 transition cursor-pointer font-semibold">
              <Sparkles className="w-3.5 h-3.5" /> AI Concierge
            </button>
          </nav>

          <div className="flex items-center gap-2.5">
            {syncEventToast && (
              <span className="hidden 2xl:inline-flex px-3 py-1 rounded-full bg-white/[0.06] border border-[#D4AF37]/40 text-[#F3D9A4] text-[11px] font-medium">
                {syncEventToast}
              </span>
            )}
            <span
              title="Kết nối thời gian thực với Trung tâm Dữ liệu AutoVerse"
              className={`hidden sm:inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-semibold border ${
                hubLive ? 'bg-emerald-500/10 border-emerald-500/25 text-emerald-300' : 'bg-zinc-900 border-white/10 text-zinc-500'
              }`}
            >
              <Radio className="w-3 h-3" /> {hubLive ? 'CONNECTED' : 'STANDBY'}
            </span>

            {user ? (
              <div className="flex items-center gap-2">
                <button
                  onClick={() => setView(user.accountType === 'employee' ? 'erp' : 'garage')}
                  className="px-3.5 py-2 rounded-xl bg-zinc-900/90 hover:bg-zinc-800 border border-[#D4AF37]/35 text-xs font-semibold text-white flex items-center gap-2 transition cursor-pointer"
                >
                  {user.accountType === 'customer' ? (
                    <Award className="w-3.5 h-3.5 text-[#D4AF37]" />
                  ) : (
                    <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
                  )}
                  <span className="max-w-[140px] truncate">{user.fullName}</span>
                </button>
                <button onClick={handleLogout} className="p-2 rounded-xl bg-white/[0.04] hover:bg-rose-500/20 text-zinc-400 hover:text-rose-300 border border-white/10 transition cursor-pointer" title="Đăng xuất">
                  <LogOut className="w-4 h-4" />
                </button>
              </div>
            ) : (
              <div className="flex items-center gap-2">
                <button
                  onClick={() => openAuth('customer')}
                  className="px-3.5 py-2 rounded-xl bg-white/[0.04] hover:bg-white/[0.09] border border-white/15 text-xs font-semibold text-zinc-100 flex items-center gap-1.5 transition cursor-pointer"
                >
                  <User className="w-3.5 h-3.5 text-[#D4AF37]" /> Tài khoản
                </button>
                <a
                  href="#private-concierge"
                  onClick={() => setView('showroom')}
                  className="hidden sm:inline-flex items-center gap-1 px-4 py-2 rounded-xl gold-gradient text-zinc-950 font-bold text-xs hover:brightness-105 transition"
                >
                  Đặt lịch Lái thử <ChevronRight className="w-3.5 h-3.5" />
                </a>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="flex-1">
        {view === 'showroom' && (
          <ShowroomPage
            user={user}
            refreshTrigger={refreshTrigger}
            selectedModelIdExternal={selectedModelFromAi}
            clearSelectedExternal={() => setSelectedModelFromAi(null)}
            onOpenAuth={() => openAuth('customer')}
            onOpenAi={() => setAiOpen(true)}
          />
        )}

        {view === 'garage' && user?.accountType === 'customer' && (
          <CustomerGaragePage user={user} refreshTrigger={refreshTrigger} onBackToShowroom={() => setView('showroom')} />
        )}
      </div>

      {/* Luxury Automotive Brand Footer */}
      <footer className="bg-[#09090C] border-t border-white/10 pt-14 pb-10 text-xs text-zinc-400 no-print">
        <div className="max-w-7xl mx-auto px-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-10 pb-10 border-b border-white/[0.07]">
          <div className="lg:col-span-4 space-y-3">
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 rounded-xl border border-[#D4AF37]/50 bg-zinc-950 flex items-center justify-center">
                <span className="font-serif-luxury text-lg font-bold text-[#E5C78E]">AV</span>
              </div>
              <div>
                <div className="font-display font-extrabold text-white tracking-[0.2em]">AUTOVERSE ATELIER</div>
                <div className="text-[10px] uppercase tracking-[0.22em] text-[#D4AF37]">Flagship Automotive Retail</div>
              </div>
            </div>
            <p className="leading-relaxed text-zinc-400">
              Hệ thống phân phối chính hãng các dòng Xe Thuần Điện (EV), Hybrid Hạng Sang (PHEV) và Xe Xăng Hiệu năng cao (ICE). Đồng bộ số khung VIN thực tế, dịch vụ hậu mãi chuẩn 5S và mạng lưới trạm sạc siêu nhanh 350kW trên toàn quốc.
            </p>
            <div className="text-[11px] text-zinc-500">
              Chính sách thuế tham chiếu theo Nghị định 51/2025/NĐ-CP (Miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết 28/02/2027).
            </div>
          </div>

          <div className="lg:col-span-3 space-y-2.5">
            <div className="text-white font-display font-bold uppercase tracking-wider text-[11px]">Danh mục Tuyển chọn</div>
            <ul className="space-y-2">
              <li><a href="#showroom-gallery" className="hover:text-[#E5C78E] transition">SUV &amp; Fastback Thuần Điện 800V</a></li>
              <li><a href="#showroom-gallery" className="hover:text-[#E5C78E] transition">Executive Sedan &amp; SUV Hybrid PHEV</a></li>
              <li><a href="#showroom-gallery" className="hover:text-[#E5C78E] transition">Coupe &amp; SUV Hiệu năng cao V6 / V8</a></li>
              <li><a href="#comparison-matrix" className="hover:text-[#E5C78E] transition">Ma trận So sánh Thông số Kỹ thuật</a></li>
            </ul>
          </div>

          <div className="lg:col-span-3 space-y-2.5">
            <div className="text-white font-display font-bold uppercase tracking-wider text-[11px]">Dịch vụ Sở hữu &amp; Hậu mãi 5S</div>
            <ul className="space-y-2">
              <li><a href="#tco-analytics" className="hover:text-[#E5C78E] transition">Hoạch định Tài chính &amp; TCO 5 Năm</a></li>
              <li><a href="#private-concierge" className="hover:text-[#E5C78E] transition">Đặt lịch Trải nghiệm Lái thử Riêng tư</a></li>
              <li><button onClick={() => openAuth('customer')} className="hover:text-[#E5C78E] transition cursor-pointer">Định giá Thu cũ Đổi mới (Trade-In)</button></li>
              <li><a href="#flagship-network" className="hover:text-[#E5C78E] transition">Bảo hành Pin Cao áp 10 Năm &amp; Cứu hộ 24/7</a></li>
            </ul>
          </div>

          <div className="lg:col-span-2 space-y-2.5">
            <div className="text-white font-display font-bold uppercase tracking-wider text-[11px]">Hệ thống &amp; Điều hành</div>
            <ul className="space-y-2">
              <li><button onClick={() => setMobileQrOpen(true)} className="hover:text-[#E5C78E] transition cursor-pointer">Ứng dụng AutoVerse Mobile</button></li>
              <li><button onClick={() => setAiOpen(true)} className="hover:text-[#E5C78E] transition cursor-pointer">Tư vấn viên AI Concierge</button></li>
              <li><button onClick={() => openAuth('employee')} className="hover:text-[#E5C78E] transition cursor-pointer">Cổng Nhân sự &amp; Quản trị DMS</button></li>
            </ul>
          </div>
        </div>

        <div className="max-w-7xl mx-auto px-6 pt-6 flex flex-wrap items-center justify-between gap-4 text-[11px] text-zinc-500">
          <div>© 2026 Công ty Cổ phần Tập đoàn AutoVerse Vietnam. Bảo lưu mọi quyền sở hữu trí tuệ.</div>
          <div className="flex items-center gap-4">
            <span>Tiêu chuẩn Bảo mật ISO/IEC 27001</span>
            <span>•</span>
            <span>Đồng bộ Dữ liệu Thời gian thực</span>
          </div>
        </div>
      </footer>

      <AuthModal open={authOpen} defaultMode={authDefaultTab} onClose={() => setAuthOpen(false)} onSuccess={handleAuthSuccess} />
      <AiCopilotWidget user={user} open={aiOpen} setOpen={setAiOpen} onSelectVehicleId={(id) => { setView('showroom'); setSelectedModelFromAi(id); }} />

      {/* Mobile App Companion Modal */}
      {mobileQrOpen && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-md flex items-center justify-center p-4" onClick={() => setMobileQrOpen(false)}>
          <div className="bg-[#0E0E12] border border-[#D4AF37]/35 rounded-3xl p-7 max-w-sm w-full text-center space-y-4 relative shadow-2xl" onClick={(e) => e.stopPropagation()}>
            <button onClick={() => setMobileQrOpen(false)} className="absolute top-4 right-4 text-zinc-400 hover:text-white cursor-pointer"><X className="w-5 h-5" /></button>
            <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[#D4AF37]/15 text-[#F3D9A4] text-[11px] font-semibold">
              <QrCode className="w-3.5 h-3.5" /> AutoVerse Companion App
            </div>
            <h3 className="font-display text-lg font-extrabold text-white">Trải nghiệm trên Thiết bị Di động</h3>
            <div className="bg-white p-3.5 rounded-2xl inline-block shadow-lg">
              <QRCodeSVG value={serverInfo?.mobileAppUrl || 'http://localhost:5174'} size={160} />
            </div>
            <p className="text-xs text-zinc-400 leading-relaxed">
              Quét mã QR để mở ứng dụng <strong>AutoVerse Mobile</strong>. Hồ sơ thành viên, Thẻ QR lái thử, Hợp đồng giữ số VIN, Trạm sạc 350kW và lịch hẹn bảo dưỡng 5S được đồng bộ tức thời.
            </p>
            <a href="http://localhost:5174" target="_blank" rel="noreferrer" className="block w-full py-3 rounded-xl gold-gradient text-zinc-950 font-extrabold text-xs">
              Mở Giao diện Di động →
            </a>
          </div>
        </div>
      )}
    </div>
  );
}
