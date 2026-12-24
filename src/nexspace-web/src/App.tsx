import React, { useEffect, useState, useCallback } from 'react';
import {
  Building2, LayoutDashboard, Map, QrCode, Wrench, Coffee, Users, UserCheck, BarChart3, Shield, LogOut, Globe, Radio,
} from 'lucide-react';
import { apiFetch, clearAuthSession, createSpaceHubConnection, getStoredUser, setAuthSession } from './api';
import type { AuthUser } from './types';
import { dict, type Lang } from './i18n';
import { LoginView } from './components/LoginView';
import { CustomerPortal } from './components/CustomerPortal';
import { Floorplan2D } from './components/Floorplan2D';
import { DashboardView, QrCheckInView, EquipmentMaintenanceView, PantryPosView } from './components/StaffOpsViews';
import { MembersPromosView, HrPayrollView, ReportsView, AdminSettingsView } from './components/StaffAdminViews';

type StaffTab = 'dashboard' | 'floorplan' | 'qr' | 'equipment' | 'pantry' | 'members' | 'hr' | 'reports' | 'admin';

export default function App() {
  const [lang, setLang] = useState<Lang>('vi');
  const [user, setUser] = useState<AuthUser | null>(() => getStoredUser<AuthUser>());
  const [activeTab, setActiveTab] = useState<StaffTab>('dashboard');
  const [refreshTrigger, setRefreshTrigger] = useState(0);
  const [liveToast, setLiveToast] = useState<string | null>(null);
  const [hubConnected, setHubConnected] = useState(false);

  const t = dict[lang];

  const refreshProfile = useCallback(async () => {
    try {
      const me = await apiFetch<any>('/api/auth/me');
      setUser((prev) => {
        if (!prev) return null;
        const updated: AuthUser = {
          ...prev,
          fullName: me.fullName,
          roleName: me.roleName,
          tierName: me.tierName ?? prev.tierName,
          points: me.points ?? prev.points,
          creditHoursBalance: me.creditHoursBalance ?? prev.creditHoursBalance,
          permissions: me.permissions ?? prev.permissions,
        };
        setAuthSession(prev.token, updated);
        return updated;
      });
    } catch {
      // token expired
    }
  }, []);

  // Kết nối SignalR Realtime cho toàn hệ thống
  useEffect(() => {
    if (!user) return;
    const conn = createSpaceHubConnection();
    conn.on('FloorplanUpdated', (evt: any) => {
      setRefreshTrigger((n) => n + 1);
      setLiveToast(`⚡ Realtime: ${evt?.eventType || 'Dữ liệu bản đồ 2D vừa cập nhật'}`);
      setTimeout(() => setLiveToast(null), 3500);
    });
    conn.start()
      .then(() => setHubConnected(true))
      .catch(() => setHubConnected(false));

    return () => {
      conn.stop();
    };
  }, [user?.token]);

  const handleLoginSuccess = (authUser: AuthUser) => {
    setAuthSession(authUser.token, authUser);
    setUser(authUser);
    setActiveTab('dashboard');
  };

  const handleLogout = () => {
    clearAuthSession();
    setUser(null);
  };

  if (!user) {
    return <LoginView lang={lang} setLang={setLang} onLoginSuccess={handleLoginSuccess} />;
  }

  if (user.accountType === 'member') {
    return (
      <CustomerPortal
        user={user}
        lang={lang}
        setLang={setLang}
        refreshTrigger={refreshTrigger}
        onLogout={handleLogout}
        onProfileRefresh={refreshProfile}
      />
    );
  }

  // Staff Portal với Sidebar lọc theo Ma trận Phân quyền RBAC thực tế!
  const permSet = new Set(user.permissions.map((p) => p.featureCode));
  const allNavItems: { id: StaffTab; label: string; icon: React.ReactNode; reqPerm?: string }[] = [
    { id: 'dashboard', label: t.dashboard, icon: <LayoutDashboard className="w-4 h-4" />, reqPerm: 'DASHBOARD' },
    { id: 'floorplan', label: t.floorplan, icon: <Map className="w-4 h-4" />, reqPerm: 'FLOORPLAN' },
    { id: 'qr', label: t.qrCheckIn, icon: <QrCode className="w-4 h-4" />, reqPerm: 'CHECKIN_QR' },
    { id: 'equipment', label: t.equipment, icon: <Wrench className="w-4 h-4" />, reqPerm: 'MAINTENANCE' },
    { id: 'pantry', label: t.pantryPos, icon: <Coffee className="w-4 h-4" />, reqPerm: 'PANTRY_POS' },
    { id: 'members', label: t.members, icon: <Users className="w-4 h-4" />, reqPerm: 'MEMBERS' },
    { id: 'hr', label: t.hrPayroll, icon: <UserCheck className="w-4 h-4" />, reqPerm: 'HR_PAYROLL' },
    { id: 'reports', label: t.reports, icon: <BarChart3 className="w-4 h-4" />, reqPerm: 'REPORTS' },
    { id: 'admin', label: t.adminRbac, icon: <Shield className="w-4 h-4" />, reqPerm: 'ADMIN_RBAC' },
  ];
  const navItems = allNavItems.filter((item) => !item.reqPerm || permSet.size === 0 || permSet.has(item.reqPerm));

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex">
      {/* Sidebar */}
      <aside className="w-64 shrink-0 bg-slate-900/90 border-r border-slate-800 flex flex-col justify-between p-4 no-print">
        <div className="space-y-6">
          <div className="flex items-center gap-3 px-2">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-indigo-500 to-cyan-400 flex items-center justify-center shadow-lg shadow-indigo-500/30">
              <Building2 className="w-5 h-5 text-white" />
            </div>
            <div>
              <div className="font-extrabold text-white text-base leading-none">NexSpace Hub</div>
              <div className="text-[10px] text-cyan-400 font-semibold mt-0.5">{t.staffPortal}</div>
            </div>
          </div>

          <nav className="space-y-1">
            {navItems.map((item) => (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`w-full flex items-center gap-2.5 px-3 py-2.5 rounded-xl text-xs font-semibold transition cursor-pointer ${
                  activeTab === item.id
                    ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-600/25'
                    : 'text-slate-400 hover:bg-slate-800 hover:text-slate-100'
                }`}
              >
                {item.icon}
                <span>{item.label}</span>
              </button>
            ))}
          </nav>
        </div>

        <div className="space-y-3 border-t border-slate-800 pt-4">
          <div className="px-2">
            <div className="text-xs font-bold text-white truncate">{user.fullName}</div>
            <div className="text-[11px] text-indigo-400 truncate">{user.roleName} • {user.code}</div>
          </div>
          <div className="flex items-center gap-2">
            <button onClick={() => setLang(lang === 'vi' ? 'en' : 'vi')} className="flex-1 py-2 rounded-xl bg-slate-800 text-xs font-semibold text-slate-200 flex items-center justify-center gap-1 cursor-pointer">
              <Globe className="w-3.5 h-3.5 text-cyan-400" /> {lang.toUpperCase()}
            </button>
            <button onClick={handleLogout} className="flex-1 py-2 rounded-xl bg-rose-500/15 border border-rose-500/30 text-rose-300 text-xs font-semibold flex items-center justify-center gap-1 hover:bg-rose-500/25 cursor-pointer">
              <LogOut className="w-3.5 h-3.5" /> {t.logout}
            </button>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <div className="flex-1 flex flex-col min-w-0">
        <header className="h-14 border-b border-slate-800 bg-slate-900/50 backdrop-blur px-6 flex items-center justify-between no-print">
          <h1 className="text-sm font-extrabold text-white">
            {navItems.find((n) => n.id === activeTab)?.label || t.dashboard}
          </h1>
          <div className="flex items-center gap-3">
            {liveToast && (
              <span className="px-3 py-1 rounded-full bg-cyan-500/20 border border-cyan-400/40 text-cyan-300 text-xs font-semibold animate-pulse">
                {liveToast}
              </span>
            )}
            <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[11px] font-semibold border ${
              hubConnected ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300' : 'bg-slate-800 border-slate-700 text-slate-400'
            }`}>
              <Radio className="w-3 h-3" /> {hubConnected ? t.realtimeLive : 'Offline'}
            </span>
          </div>
        </header>

        <main className="p-6 max-w-[1600px] w-full mx-auto">
          {activeTab === 'dashboard' && <DashboardView lang={lang} refreshTrigger={refreshTrigger} />}
          {activeTab === 'floorplan' && <Floorplan2D user={user} lang={lang} refreshTrigger={refreshTrigger} />}
          {activeTab === 'qr' && <QrCheckInView refreshTrigger={refreshTrigger} />}
          {activeTab === 'equipment' && <EquipmentMaintenanceView />}
          {activeTab === 'pantry' && <PantryPosView />}
          {activeTab === 'members' && <MembersPromosView />}
          {activeTab === 'hr' && <HrPayrollView />}
          {activeTab === 'reports' && <ReportsView lang={lang} />}
          {activeTab === 'admin' && <AdminSettingsView />}
        </main>
      </div>
    </div>
  );
}
