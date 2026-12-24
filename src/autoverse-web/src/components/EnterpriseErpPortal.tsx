import React, { useEffect, useState, useCallback } from 'react';
import {
  LayoutDashboard, Car, Users, FileText, Wrench, BatteryCharging, UserCheck, Bot, Shield, Download, Printer,
  Smartphone, Plus, CheckCircle2, QrCode, Database, Cpu, Zap, Lock, UserCog, RefreshCw, Send, AlertTriangle, LogOut, Eye,
} from 'lucide-react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';
import { apiFetch, downloadAuthFile, formatBillion, formatVnd, type AuthUser } from '../api';

type ErpTab = 'bi' | 'auto_ops' | 'inventory' | 'crm' | 'orders' | 'service' | 'hr' | 'staff' | 'ai' | 'admin';

export const EnterpriseErpPortal: React.FC<{
  user: AuthUser;
  refreshTrigger: number;
  onBackToShowroom: () => void;
  onSwitchAccount: () => void;
  onLogout: () => void;
}> = ({ user, refreshTrigger, onBackToShowroom, onSwitchAccount, onLogout }) => {
  const [tab, setTab] = useState<ErpTab>('bi');
  const [dash, setDash] = useState<any>(null);
  const [autoOps, setAutoOps] = useState<any>(null);
  const [staffData, setStaffData] = useState<any>(null);
  const [inventory, setInventory] = useState<any[]>([]);
  const [models, setModels] = useState<any[]>([]);
  const [leads, setLeads] = useState<any[]>([]);
  const [testDrives, setTestDrives] = useState<any[]>([]);
  const [orders, setOrders] = useState<any[]>([]);
  const [tradeIns, setTradeIns] = useState<any[]>([]);
  const [promos, setPromos] = useState<any[]>([]);
  const [contractOrder, setContractOrder] = useState<any | null>(null);
  const [services, setServices] = useState<any[]>([]);
  const [parts, setParts] = useState<any[]>([]);
  const [chargers, setChargers] = useState<any[]>([]);
  const [hrData, setHrData] = useState<any>(null);
  const [aiLogs, setAiLogs] = useState<any>(null);
  const [rbac, setRbac] = useState<any>(null);
  const [settings, setSettings] = useState<any[]>([]);
  const [toast, setToast] = useState<{ ok: boolean; text: string } | null>(null);

  // Executive AI Management Copilot State
  const [execInput, setExecInput] = useState('');
  const [execLoading, setExecLoading] = useState(false);
  const [execMessages, setExecMessages] = useState<{ role: 'user' | 'ai'; text: string }[]>([
    {
      role: 'ai',
      text: 'Chào mừng đến với **AI Quản trị Điều hành (AutoVerse Executive Copilot)**. Tôi giám sát trực tiếp 28 bảng dữ liệu thời gian thực: Hàng đợi Auto-Ưu tiên SLA, rủi ro tồn kho VIN/Phụ tùng, hiệu suất KPI nhân sự và biên lợi nhuận gộp. Hãy chọn chỉ thị tự động bên trái hoặc đặt câu hỏi điều hành!',
    },
  ]);

  // Forms State
  const [newVin, setNewVin] = useState('');
  const [newVinModel, setNewVinModel] = useState(1);
  const [newVinColor, setNewVinColor] = useState('Obsidian Carbon Black');
  const [qrInput, setQrInput] = useState('');
  const [newPromoCode, setNewPromoCode] = useState('');
  const [newPromoTitle, setNewPromoTitle] = useState('');
  const [newPromoAmount, setNewPromoAmount] = useState('30000000');

  // New Staff Account Form State
  const [empName, setEmpName] = useState('');
  const [empEmail, setEmpEmail] = useState('');
  const [empPhone, setEmpPhone] = useState('');
  const [empPassword, setEmpPassword] = useState('123456');
  const [empRoleId, setEmpRoleId] = useState(3);
  const [empDeptId, setEmpDeptId] = useState(2);
  const [empShowroomId, setEmpShowroomId] = useState(1);
  const [empTarget] = useState('5000000000');

  const flash = (text: string, ok = true) => {
    setToast({ ok, text });
    setTimeout(() => setToast(null), 4200);
  };

  const loadAll = useCallback(async () => {
    try {
      const [d, ao, stf, inv, md, ld, td, od, ti, pr, sv, pt, ch, hr, ai, rb, st] = await Promise.all([
        apiFetch('/api/enterprise/dashboard'),
        apiFetch('/api/enterprise/auto-ops'),
        apiFetch('/api/enterprise/employees'),
        apiFetch('/api/vehicles/inventory'),
        apiFetch('/api/vehicles/models'),
        apiFetch('/api/sales/leads'),
        apiFetch('/api/sales/test-drives'),
        apiFetch('/api/sales/orders'),
        apiFetch('/api/sales/trade-ins'),
        apiFetch('/api/enterprise/promotions'),
        apiFetch('/api/servicecenter/appointments'),
        apiFetch('/api/servicecenter/parts'),
        apiFetch('/api/servicecenter/charging-stations'),
        apiFetch('/api/enterprise/hr-payroll'),
        apiFetch('/api/aicopilot/analytics'),
        apiFetch('/api/enterprise/rbac'),
        apiFetch('/api/enterprise/settings'),
      ]);
      setDash(d); setAutoOps(ao); setStaffData(stf); setInventory(inv); setModels(md); setLeads(ld); setTestDrives(td);
      setOrders(od); setTradeIns(ti); setPromos(pr); setServices(sv); setParts(pt); setChargers(ch); setHrData(hr);
      setAiLogs(ai); setRbac(rb); setSettings(st);
    } catch (e) { console.error(e); }
  }, []);

  useEffect(() => { loadAll(); }, [loadAll, refreshTrigger, user.userId]);

  const permMap = new Map(user.permissions.map((p) => [p.featureCode, p]));
  const canView = (code: string) => user.permissions.length === 0 || permMap.get(code)?.canView === true;
  const canEdit = (code: string) => user.roleName.includes('Admin') || permMap.get(code)?.canEdit === true;

  const allTabs: { id: ErpTab; label: string; icon: React.ReactNode; req: string; badge?: number }[] = [
    { id: 'bi', label: 'Trung tâm BI Điều hành', icon: <LayoutDashboard className="w-4 h-4" />, req: 'BI_DASHBOARD' },
    { id: 'auto_ops', label: 'Auto-Ưu tiên & AI Quản trị', icon: <Cpu className="w-4 h-4" />, req: 'AUTO_PRIORITY_ENGINE', badge: autoOps?.stats?.p1Critical || 0 },
    { id: 'crm', label: 'CRM Ưu tiên & Lái thử QR', icon: <Users className="w-4 h-4" />, req: 'CRM_PIPELINE' },
    { id: 'orders', label: 'Hợp đồng A4 & Đặt cọc VIN', icon: <FileText className="w-4 h-4" />, req: 'ORDERS_CONTRACT' },
    { id: 'inventory', label: 'Kho xe theo Số khung VIN', icon: <Car className="w-4 h-4" />, req: 'VIN_INVENTORY' },
    { id: 'service', label: 'Xưởng 5S, Pin EV & Sạc', icon: <Wrench className="w-4 h-4" />, req: 'SERVICE_CENTER' },
    { id: 'hr', label: 'Bảng Lương & Hoa hồng', icon: <UserCheck className="w-4 h-4" />, req: 'HR_COMMISSION' },
    { id: 'staff', label: 'Tài khoản Nhân sự & Role', icon: <UserCog className="w-4 h-4" />, req: 'STAFF_ACCOUNTS' },
    { id: 'ai', label: 'Nhật ký Tư vấn AI', icon: <Bot className="w-4 h-4" />, req: 'AI_ANALYTICS' },
    { id: 'admin', label: 'Ma trận RBAC & Kiểm toán', icon: <Shield className="w-4 h-4" />, req: 'ADMIN_SYSTEM' },
  ];
  const visibleTabs = allTabs.filter((x) => canView(x.req));
  const activeTabMeta = allTabs.find((x) => x.id === tab) || visibleTabs[0];
  const activeTabCanEdit = activeTabMeta ? canEdit(activeTabMeta.req) : false;

  useEffect(() => {
    if (!visibleTabs.some((t) => t.id === tab) && visibleTabs.length > 0) {
      setTab(visibleTabs[0].id);
    }
  }, [user.userId, visibleTabs, tab]);

  const sendExecQuestion = async (overrideMsg?: string) => {
    const q = (overrideMsg ?? execInput).trim();
    if (!q || execLoading) return;
    setExecInput('');
    setExecMessages((prev) => [...prev, { role: 'user', text: q }]);
    setExecLoading(true);
    try {
      const res = await apiFetch('/api/aicopilot/executive-chat', {
        method: 'POST',
        body: JSON.stringify({ message: q }),
      });
      setExecMessages((prev) => [...prev, { role: 'ai', text: res.reply }]);
    } catch (err: any) {
      setExecMessages((prev) => [...prev, { role: 'ai', text: err.message }]);
    } finally {
      setExecLoading(false);
    }
  };

  const runAutoOptimize = async () => {
    try {
      const res = await apiFetch('/api/enterprise/auto-ops/run', { method: 'POST' });
      flash(res.message);
      loadAll();
    } catch (err: any) {
      flash(err.message, false);
    }
  };

  const executeAiInsight = async (id: number) => {
    try {
      const res = await apiFetch(`/api/enterprise/ai-insights/${id}/execute`, { method: 'POST' });
      flash(res.message);
      loadAll();
    } catch (err: any) {
      flash(err.message, false);
    }
  };

  const handleAddVin = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const md = models.find((m) => m.modelId === newVinModel);
      await apiFetch('/api/vehicles/inventory', {
        method: 'POST',
        body: JSON.stringify({
          vinNumber: newVin,
          modelId: newVinModel,
          showroomId: 1,
          exteriorColor: newVinColor,
          interiorTrim: 'Da Nappa Thủ Công',
          manufactureYear: 2026,
          costPrice: Math.round((md?.basePrice || 1500000000) * 0.85),
          sellingPrice: md?.basePrice || 1500000000,
          status: 'ShowroomDisplay',
        }),
      });
      setNewVin('');
      flash('Đã nhập xe mới theo số khung VIN & đồng bộ sang Showroom!');
      loadAll();
    } catch (err: any) { flash(err.message, false); }
  };

  const handleCreateEmployee = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await apiFetch('/api/enterprise/employees', {
        method: 'POST',
        body: JSON.stringify({
          fullName: empName,
          gender: 'Nam',
          phone: empPhone,
          email: empEmail,
          password: empPassword,
          showroomId: empShowroomId,
          departmentId: empDeptId,
          roleId: empRoleId,
          salesTargetMonthly: Number(empTarget) || 0,
        }),
      });
      setEmpName(''); setEmpEmail(''); setEmpPhone('');
      flash(res.message);
      loadAll();
    } catch (err: any) { flash(err.message, false); }
  };

  const handleQrScan = async (token?: string) => {
    const code = (token ?? qrInput).trim();
    if (!code) return;
    try {
      const res = await apiFetch('/api/sales/test-drives/qr-checkin', { method: 'POST', body: JSON.stringify({ qrToken: code }) });
      flash(res.message);
      setQrInput('');
      loadAll();
    } catch (err: any) { flash(err.message, false); }
  };

  const updateRbacCell = async (roleId: number, featureId: number, nextView: boolean, nextEdit: boolean) => {
    try {
      const res = await apiFetch('/api/enterprise/rbac', {
        method: 'PUT',
        body: JSON.stringify({ roleId, featureId, canView: nextView, canEdit: nextEdit }),
      });
      flash(res.message);
      loadAll();
    } catch (err: any) { flash(err.message, false); }
  };

  const tierStyle = (tier: string) =>
    tier === 'P1_CRITICAL'
      ? 'bg-rose-500/20 border-rose-500/50 text-rose-300'
      : tier === 'P2_HIGH'
      ? 'bg-[#D4AF37]/20 border-[#D4AF37]/50 text-[#F3D9A4]'
      : 'bg-cyan-500/15 border-cyan-500/35 text-cyan-300';

  const renderBoldMd = (txt: string) =>
    txt.split('\n').map((line, i) => (
      <p key={i} className={line.trim() === '' ? 'h-1.5' : 'leading-relaxed'}>
        {line.split(/(\*\*.*?\*\*)/g).map((p, j) =>
          p.startsWith('**') && p.endsWith('**') ? <strong key={j} className="text-[#F3D9A4]">{p.slice(2, -2)}</strong> : <span key={j}>{p}</span>
        )}
      </p>
    ));

  return (
    <div className="min-h-screen flex bg-[#060608]">
      {/* Executive DMS Sidebar */}
      <aside className="w-68 shrink-0 bg-[#0B0B0F] border-r border-white/10 p-4 flex flex-col justify-between no-print">
        <div className="space-y-5">
          <div className="px-2.5 flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl border border-[#D4AF37]/50 bg-zinc-950 flex items-center justify-center">
              <span className="font-serif-luxury text-lg font-bold text-[#E5C78E]">AV</span>
            </div>
            <div>
              <div className="text-[9px] uppercase tracking-[0.24em] text-[#D4AF37] font-bold">Autonomous DMS / ERP</div>
              <div className="font-display text-base font-extrabold text-white">AutoVerse Command</div>
            </div>
          </div>

          <nav className="space-y-1">
            {visibleTabs.map((t) => (
              <button
                key={t.id}
                onClick={() => setTab(t.id)}
                className={`w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-semibold transition cursor-pointer ${
                  tab === t.id ? 'gold-gradient text-zinc-950 font-extrabold' : 'text-zinc-400 hover:bg-white/[0.04] hover:text-white'
                }`}
              >
                <span className="flex items-center gap-2.5">{t.icon} {t.label}</span>
                {t.badge ? (
                  <span className={`px-1.5 py-0.5 rounded-full text-[10px] font-extrabold ${tab === t.id ? 'bg-zinc-950 text-[#F3D9A4]' : 'bg-rose-500/25 text-rose-300'}`}>
                    {t.badge} P1
                  </span>
                ) : null}
              </button>
            ))}
          </nav>
        </div>

        <div className="space-y-2 border-t border-white/10 pt-4">
          <div className="p-3 rounded-2xl bg-zinc-950 border border-white/10 text-xs space-y-1">
            <div className="flex items-center justify-between">
              <span className="text-[10px] font-mono text-[#D4AF37]">{user.code}</span>
              <span className="px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-300 text-[10px] font-bold">
                {user.permissions.filter((p) => p.canEdit).length} Sửa / {user.permissions.length} Xem
              </span>
            </div>
            <div className="font-bold text-white truncate">{user.fullName}</div>
            <div className="text-[11px] text-zinc-400 truncate">{user.roleName}</div>
          </div>

          <button onClick={onSwitchAccount} className="w-full py-2 rounded-xl bg-zinc-900 hover:bg-zinc-800 border border-[#D4AF37]/30 text-xs font-semibold text-[#F3D9A4] cursor-pointer">
            Đổi Tài khoản / Kiểm tra Role
          </button>
          <div className="grid grid-cols-2 gap-1.5">
            <button onClick={onBackToShowroom} className="py-2 rounded-xl bg-zinc-900 border border-white/10 text-[11px] font-semibold text-zinc-300 hover:text-white cursor-pointer">
              ← Showroom
            </button>
            <button onClick={onLogout} className="py-2 rounded-xl bg-rose-500/10 border border-rose-500/25 text-[11px] font-semibold text-rose-300 hover:bg-rose-500/20 flex items-center justify-center gap-1 cursor-pointer">
              <LogOut className="w-3.5 h-3.5" /> Thoát
            </button>
          </div>
        </div>
      </aside>

      {/* Main Operations Workspace */}
      <main className="flex-1 p-6 max-w-[1600px] mx-auto w-full space-y-6 overflow-x-hidden">
        {/* Top Role & Permission Scope Banner */}
        <div className="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-white/10 no-print">
          <div className="flex items-center gap-2.5 text-xs">
            <span className="text-zinc-400">Phân hệ hiện tại:</span>
            <strong className="text-white">{activeTabMeta?.label}</strong>
            {activeTabCanEdit ? (
              <span className="px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/35 text-emerald-300 text-[10px] font-bold">
                Quyền Chỉnh sửa &amp; Thực thi (Full Edit)
              </span>
            ) : (
              <span className="px-2.5 py-0.5 rounded-full bg-amber-500/15 border border-amber-500/35 text-amber-300 text-[10px] font-bold inline-flex items-center gap-1">
                <Eye className="w-3 h-3" /> Chế độ Chỉ xem theo Phân quyền (Read-Only)
              </span>
            )}
          </div>
          <div className="text-[11px] text-zinc-400">
            Nguồn dữ liệu: <strong className="text-zinc-200">SQL Server AutoVerseDB (28 Bảng 3NF)</strong> • Đồng bộ SignalR
          </div>
        </div>

        {toast && (
          <div className={`p-3.5 rounded-xl border text-xs font-bold flex items-center gap-2 no-print ${
            toast.ok ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300' : 'bg-rose-500/15 border-rose-500/40 text-rose-300'
          }`}>
            {toast.ok ? <CheckCircle2 className="w-4 h-4 shrink-0" /> : <AlertTriangle className="w-4 h-4 shrink-0" />}
            <span>{toast.text}</span>
          </div>
        )}

        {/* ==================== TAB 1: EXECUTIVE BI COMMAND CENTER ==================== */}
        {tab === 'bi' && dash && (
          <div className="space-y-6">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="font-display text-2xl font-extrabold text-white">Trung tâm Điều hành Doanh nghiệp (Executive BI)</h2>
                <p className="text-xs text-zinc-400">Hợp nhất thời gian thực từ Showroom Flagship, Mobile App &amp; Hệ thống Auto-Ưu tiên AI</p>
              </div>
              <div className="flex gap-2 no-print">
                <button onClick={() => setTab('auto_ops')} className="px-4 py-2 rounded-xl gold-gradient text-zinc-950 text-xs font-extrabold flex items-center gap-1.5 cursor-pointer">
                  <Zap className="w-4 h-4" /> Điều phối Auto-Ưu tiên ({dash.kpis.p1CriticalCount} P1)
                </button>
                <button onClick={() => downloadAuthFile('/api/enterprise/export/orders-csv', 'AutoVerse_Sales_Report.csv')} className="px-4 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                  <Download className="w-4 h-4" /> Xuất CSV Doanh thu
                </button>
                <button onClick={() => window.print()} className="px-4 py-2 rounded-xl bg-zinc-900 border border-white/10 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                  <Printer className="w-4 h-4" /> In Báo cáo A4
                </button>
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400">Tổng Doanh thu Hợp nhất</div>
                <div className="font-display text-2xl font-extrabold text-[#F3D9A4] mt-1">{formatBillion(dash.kpis.totalRevenue)}</div>
                <div className="text-[11px] text-emerald-400 mt-1">Lợi nhuận gộp ước tính: +{formatBillion(dash.kpis.grossProfit)}</div>
              </div>
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400">Năng lực Kho Số khung VIN</div>
                <div className="font-display text-2xl font-extrabold text-white mt-1">{dash.kpis.availableVins} / {dash.kpis.totalVins} VIN</div>
                <div className="text-[11px] text-emerald-400 mt-1">Danh mục Thuần Điện EV: {dash.kpis.evVins} VIN</div>
              </div>
              <div className="luxury-card rounded-2xl p-5 border-rose-500/25">
                <div className="text-xs text-zinc-400">Hàng đợi Auto-Ưu tiên &amp; AI Ops</div>
                <div className="font-display text-2xl font-extrabold text-rose-300 mt-1">{dash.kpis.p1CriticalCount} P1 Khẩn cấp</div>
                <div className="text-[11px] text-[#E5C78E] mt-1">Tổng {dash.kpis.openQueueCount} tác vụ SLA • {dash.kpis.activeAiInsights} chỉ thị AI</div>
              </div>
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400 flex items-center gap-1"><Smartphone className="w-3.5 h-3.5 text-cyan-400" /> Đa kênh &amp; Cảnh báo Xưởng 5S</div>
                <div className="font-display text-2xl font-extrabold text-cyan-400 mt-1">{dash.kpis.mobileSyncCount} Sync Mobile</div>
                <div className="text-[11px] text-rose-400 mt-1">Vật tư 5S dưới ngưỡng an toàn: {dash.kpis.lowStockPartsCount} mã</div>
              </div>
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-7 luxury-card rounded-3xl p-5">
                <h3 className="font-display text-sm font-bold text-white mb-4">Cơ cấu Doanh thu &amp; Biên Lợi nhuận theo Hệ truyền động (EV vs Hybrid vs Petrol)</h3>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={dash.byFuelType}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#27272A" />
                      <XAxis dataKey="fuelType" stroke="#a1a1aa" fontSize={12} />
                      <YAxis stroke="#a1a1aa" fontSize={11} tickFormatter={(v) => `${(v / 1e9).toFixed(1)}B`} />
                      <Tooltip contentStyle={{ backgroundColor: '#111114', border: '1px solid #3f3f46', borderRadius: 12, fontSize: 12 }} formatter={(v: any) => formatVnd(Number(v))} />
                      <Bar dataKey="revenue" name="Doanh thu" fill="#D4AF37" radius={[6, 6, 0, 0]} />
                      <Bar dataKey="profit" name="Lợi nhuận gộp" fill="#10b981" radius={[6, 6, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>

              <div className="xl:col-span-5 luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display text-sm font-bold text-white">Giao dịch Hợp đồng Gần nhất (Web &amp; Mobile App)</h3>
                <div className="space-y-2 text-xs">
                  {dash.recentOrders.map((o: any) => (
                    <div key={o.orderCode} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex justify-between items-center">
                      <div>
                        <div className="font-mono text-[#E2C08D] font-bold">{o.orderCode} <span className="px-1.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300 text-[10px]">{o.sourcePlatform}</span></div>
                        <div className="font-bold text-white mt-0.5">{o.modelName} ({o.fuelType})</div>
                        <div className="text-[11px] text-zinc-400">{o.customerName} • VIN: {o.vinNumber}</div>
                      </div>
                      <div className="text-right">
                        <div className="font-bold text-emerald-400">{formatBillion(o.totalOnRoadPrice)}</div>
                        <div className="text-[10px] text-zinc-400">{o.status}</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {/* ==================== TAB 2: AUTO-PRIORITY ENGINE & AI EXECUTIVE MANAGEMENT ==================== */}
        {tab === 'auto_ops' && autoOps && (
          <div className="space-y-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div>
                <div className="text-[10px] uppercase tracking-[0.24em] text-[#D4AF37] font-bold">Autonomous Enterprise Intelligence</div>
                <h2 className="font-display text-2xl font-extrabold text-white mt-0.5">Cơ chế Auto-Ưu tiên Tự động, Điều phối SLA &amp; AI Quản trị</h2>
              </div>
              <button
                onClick={runAutoOptimize}
                className="px-5 py-2.5 rounded-xl gold-gradient text-zinc-950 font-extrabold text-xs flex items-center gap-2 cursor-pointer hover:brightness-105 shadow-lg shadow-[#D4AF37]/15"
              >
                <RefreshCw className="w-4 h-4" /> Chạy Auto-Ưu tiên &amp; Cân bằng Tải Toàn hệ thống
              </button>
            </div>

            {/* Auto-Ops Live KPIs */}
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 text-xs">
              <div className="luxury-card rounded-2xl p-4">
                <div className="text-zinc-400">Hồ sơ Ưu tiên P1_CRITICAL (SLA 15p)</div>
                <div className="font-display text-2xl font-extrabold text-rose-400 mt-1">{autoOps.stats.p1Critical} nhiệm vụ</div>
                <div className="text-[11px] text-zinc-400 mt-0.5">Quá hạn tự leo thang: {autoOps.stats.overdueSla}</div>
              </div>
              <div className="luxury-card rounded-2xl p-4">
                <div className="text-zinc-400">Điểm Auto-Priority Trung bình</div>
                <div className="font-display text-2xl font-extrabold text-[#F3D9A4] mt-1">{autoOps.stats.avgPriorityScore} / 100</div>
                <div className="text-[11px] text-emerald-400 mt-0.5">Đã xử lý hoàn tất: {autoOps.stats.completedCount}</div>
              </div>
              <div className="luxury-card rounded-2xl p-4">
                <div className="text-zinc-400">Luật Tự động Đang Kích hoạt</div>
                <div className="font-display text-2xl font-extrabold text-white mt-1">{autoOps.stats.activeRules} Rules</div>
                <div className="text-[11px] text-cyan-300 mt-0.5">Tổng lượt kích hoạt tự động: {autoOps.stats.totalRuleTriggers}</div>
              </div>
              <div className="luxury-card rounded-2xl p-4">
                <div className="text-zinc-400">Giá trị Tác động từ Đề xuất AI</div>
                <div className="font-display text-2xl font-extrabold text-emerald-400 mt-1">{formatBillion(autoOps.stats.potentialAiImpactVnd)}</div>
                <div className="text-[11px] text-zinc-400 mt-0.5">Sẵn sàng thực thi tự động 1 chạm</div>
              </div>
            </div>

            {/* AI Executive Directives + Interactive Executive AI Copilot */}
            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-7 luxury-card rounded-3xl p-5 space-y-3.5">
                <div className="flex items-center justify-between">
                  <h3 className="font-display font-bold text-white text-sm flex items-center gap-2">
                    <Zap className="w-4 h-4 text-[#D4AF37]" /> Chỉ thị Chiến lược &amp; Xử lý Điểm nghẽn từ AI Quản trị
                  </h3>
                  <span className="text-[11px] text-zinc-400">1-Click Autonomous Execution</span>
                </div>
                <div className="space-y-3 text-xs">
                  {autoOps.insights.map((ins: any) => (
                    <div key={ins.insightId} className={`p-4 rounded-2xl bg-zinc-950 border space-y-2 ${ins.status === 'Executed' ? 'border-emerald-500/30 opacity-80' : 'border-[#D4AF37]/30'}`}>
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <span className={`px-2 py-0.5 rounded-full text-[10px] font-extrabold ${
                            ins.severity === 'Critical' ? 'bg-rose-500/20 text-rose-300' : ins.severity === 'Opportunity' ? 'bg-[#D4AF37]/20 text-[#F3D9A4]' : 'bg-cyan-500/20 text-cyan-300'
                          }`}>
                            {ins.severity.toUpperCase()} • {ins.domain}
                          </span>
                          <span className="text-[11px] font-mono text-zinc-400">{ins.insightCode} • Độ tin cậy {ins.confidencePercent}%</span>
                        </div>
                        <span className="text-emerald-400 font-bold">Tác động: ~{formatBillion(ins.estimatedImpactVnd)}</span>
                      </div>
                      <div className="font-bold text-white text-sm">{ins.title}</div>
                      <p className="text-zinc-400 leading-relaxed">{ins.executiveSummary}</p>
                      <div className="pt-1 flex flex-wrap items-center justify-between gap-3">
                        <span className="text-[11px] text-[#E5C78E] font-medium">→ {ins.recommendedAction}</span>
                        {ins.status === 'Executed' ? (
                          <span className="px-3 py-1.5 rounded-xl bg-emerald-500/15 text-emerald-300 font-bold text-[11px]">
                            ✓ Đã thực thi tự động
                          </span>
                        ) : (
                          <button
                            onClick={() => executeAiInsight(ins.insightId)}
                            className="px-3.5 py-1.5 rounded-xl gold-gradient text-zinc-950 font-extrabold text-[11px] cursor-pointer hover:brightness-105"
                          >
                            Phê duyệt &amp; Thực thi AI ngay
                          </button>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Interactive AI Management Assistant */}
              <div className="xl:col-span-5 luxury-card rounded-3xl p-5 flex flex-col justify-between space-y-3 h-[540px]">
                <div>
                  <div className="font-display font-bold text-white text-sm flex items-center gap-2">
                    <Bot className="w-4 h-4 text-[#D4AF37]" /> Trợ lý AI Điều hành Doanh nghiệp (Executive Copilot)
                  </div>
                  <div className="text-[11px] text-zinc-400 mt-0.5">Phân tích trực tiếp doanh số, SLA, tồn kho VIN &amp; hiệu suất nhân sự</div>
                </div>

                <div className="flex-1 overflow-y-auto space-y-2.5 pr-1 text-xs">
                  {execMessages.map((m, idx) => (
                    <div key={idx} className={`p-3 rounded-2xl ${m.role === 'user' ? 'bg-[#D4AF37]/20 border border-[#D4AF37]/40 text-white ml-8' : 'bg-zinc-950 border border-white/10 text-zinc-200 mr-4 space-y-1'}`}>
                      {m.role === 'ai' ? renderBoldMd(m.text) : m.text}
                    </div>
                  ))}
                  {execLoading && <div className="text-[11px] text-zinc-400 italic">AI Quản trị đang truy vấn 28 bảng dữ liệu...</div>}
                </div>

                <div className="space-y-2">
                  <div className="flex flex-wrap gap-1.5">
                    {[
                      'Hồ sơ VIP nào cần ưu tiên gọi ngay?',
                      'Phân tích vốn tồn kho VIN & phụ tùng',
                      'Đánh giá KPI & cân bằng tải nhân sự Sales',
                    ].map((p) => (
                      <button
                        key={p}
                        onClick={() => sendExecQuestion(p)}
                        className="px-2.5 py-1 rounded-full bg-zinc-950 border border-white/10 hover:border-[#D4AF37]/50 text-[10px] text-zinc-300 cursor-pointer"
                      >
                        {p}
                      </button>
                    ))}
                  </div>
                  <form onSubmit={(e) => { e.preventDefault(); sendExecQuestion(); }} className="flex gap-2">
                    <input
                      value={execInput}
                      onChange={(e) => setExecInput(e.target.value)}
                      placeholder="Hỏi AI Quản trị về doanh thu, SLA, tồn kho, nhân sự..."
                      className="flex-1 px-3 py-2 rounded-xl bg-zinc-950 border border-white/12 text-xs text-white focus:outline-none focus:border-[#D4AF37]"
                    />
                    <button type="submit" disabled={execLoading} className="px-3.5 py-2 rounded-xl gold-gradient text-zinc-950 font-bold cursor-pointer">
                      <Send className="w-4 h-4" />
                    </button>
                  </form>
                </div>
              </div>
            </div>

            {/* Unified Auto-Priority SLA Work Queue */}
            <div className="luxury-card rounded-3xl p-5 space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h3 className="font-display font-bold text-white text-sm">Hàng đợi Công việc Tự động Ưu tiên &amp; Cam kết SLA (Xếp hạng Điểm 99 → 0)</h3>
                <span className="text-[11px] text-zinc-400">Tự động gom từ Đặt cọc VIN, CRM Leads, Lái thử QR, Thu cũ &amp; Xưởng 5S</span>
              </div>
              <div className="space-y-2.5 text-xs">
                {autoOps.workQueue.map((w: any) => (
                  <div key={w.workItemId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex flex-col lg:flex-row lg:items-center justify-between gap-3">
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className={`px-2.5 py-0.5 rounded-full border text-[10px] font-extrabold ${tierStyle(w.priorityTier)}`}>
                          {w.priorityTier} • {w.priorityScore}/100đ
                        </span>
                        <span className="font-mono text-[#E5C78E] font-bold">{w.workCode} ({w.sourceType}: {w.sourceRefCode})</span>
                        <span className={`text-[11px] font-semibold ${w.isOverdue ? 'text-rose-400' : 'text-emerald-400'}`}>
                          {w.status === 'Completed' ? '✓ Hoàn thành' : w.isOverdue ? '⚠ Quá hạn SLA — Cần xử lý ngay' : `⏱ Hạn SLA còn ${w.minutesLeft} phút`}
                        </span>
                      </div>
                      <div className="font-bold text-white text-sm">{w.title}</div>
                      <div className="text-zinc-400">Logic chấm điểm: <span className="text-zinc-300">{w.autoReason}</span></div>
                      <div className="text-[#E5C78E] font-medium">{w.aiNextAction}</div>
                    </div>

                    <div className="flex flex-wrap items-center gap-2 shrink-0">
                      <select
                        value={w.assignedEmployeeId || ''}
                        onChange={(e) => apiFetch(`/api/enterprise/auto-ops/queue/${w.workItemId}`, { method: 'PATCH', body: JSON.stringify({ assignedEmployeeId: Number(e.target.value) }) }).then(() => { flash('Đã điều chuyển nhân sự phụ trách!'); loadAll(); })}
                        className="px-2.5 py-1.5 rounded-xl bg-zinc-900 border border-white/15 text-zinc-200 text-[11px]"
                      >
                        {staffData?.employees?.map((emp: any) => (
                          <option key={emp.employeeId} value={emp.employeeId}>{emp.fullName} ({emp.roleCode})</option>
                        ))}
                      </select>

                      <select
                        value={w.status}
                        onChange={(e) => apiFetch(`/api/enterprise/auto-ops/queue/${w.workItemId}`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật tiến độ tác vụ SLA!'); loadAll(); })}
                        className="px-2.5 py-1.5 rounded-xl bg-zinc-900 border border-[#D4AF37]/40 text-[#F3D9A4] font-bold text-[11px]"
                      >
                        {['Pending', 'InProgress', 'Escalated', 'Completed'].map((s) => <option key={s} value={s}>{s}</option>)}
                      </select>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Automation Rules Table */}
            <div className="luxury-card rounded-3xl p-5 overflow-x-auto space-y-3">
              <h3 className="font-display font-bold text-white text-sm">Tập Luật Chấm điểm &amp; Phân bổ Tự động (`AutomationRules`)</h3>
              <table className="w-full text-xs text-left">
                <thead className="text-zinc-400 border-b border-white/10">
                  <tr><th className="py-2">Mã Luật</th><th>Tên Quy tắc Tự động</th><th>Biểu thức Điều kiện</th><th>Điểm cộng</th><th>Cam kết SLA</th><th>Lượt chạy</th><th>Trạng thái</th></tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {autoOps.rules.map((r: any) => (
                    <tr key={r.ruleId}>
                      <td className="py-2.5 font-mono text-[#E5C78E] font-bold">{r.ruleCode}</td>
                      <td className="font-semibold text-white">{r.name}</td>
                      <td className="font-mono text-[11px] text-zinc-400">{r.conditionExpression}</td>
                      <td className="text-emerald-400 font-bold">+{r.priorityBoost}đ</td>
                      <td>{r.slaMinutes} phút</td>
                      <td className="font-mono text-cyan-300">{r.executionCount} lần</td>
                      <td>
                        <button
                          disabled={!canEdit('ADMIN_SYSTEM')}
                          onClick={() => apiFetch(`/api/enterprise/auto-ops/rules/${r.ruleId}/toggle`, { method: 'PATCH' }).then(() => { flash('Đã cập nhật trạng thái luật tự động!'); loadAll(); }).catch((e) => flash(e.message, false))}
                          className={`px-2.5 py-1 rounded-lg text-[10px] font-bold cursor-pointer disabled:opacity-50 ${r.isActive ? 'bg-emerald-500/20 text-emerald-300' : 'bg-zinc-800 text-zinc-400'}`}
                        >
                          {r.isActive ? 'Đang Bật' : 'Tạm Tắt'}
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* ==================== TAB 3: VIN FLEET INVENTORY ==================== */}
        {tab === 'inventory' && (
          <div className="space-y-5">
            {canEdit('VIN_INVENTORY') ? (
              <form onSubmit={handleAddVin} className="luxury-card rounded-3xl p-5 grid grid-cols-1 md:grid-cols-5 gap-3 items-end text-xs">
                <div>
                  <label className="text-zinc-400 block mb-1">Số khung VIN mới</label>
                  <input required value={newVin} onChange={(e) => setNewVin(e.target.value.toUpperCase())} placeholder="AVEV900VN26000099" className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white font-mono" />
                </div>
                <div>
                  <label className="text-zinc-400 block mb-1">Dòng xe</label>
                  <select value={newVinModel} onChange={(e) => setNewVinModel(Number(e.target.value))} className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white">
                    {models.map((m) => <option key={m.modelId} value={m.modelId}>{m.name} ({m.fuelType})</option>)}
                  </select>
                </div>
                <div>
                  <label className="text-zinc-400 block mb-1">Màu sơn ngoại thất</label>
                  <input required value={newVinColor} onChange={(e) => setNewVinColor(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white" />
                </div>
                <button type="submit" className="md:col-span-2 py-2.5 rounded-xl gold-gradient text-zinc-950 font-extrabold flex items-center justify-center gap-1.5 cursor-pointer">
                  <Plus className="w-4 h-4" /> Nhập xe VIN vào Kho &amp; Đồng bộ Showroom
                </button>
              </form>
            ) : (
              <div className="p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 text-amber-200 text-xs flex items-center gap-2">
                <Lock className="w-4 h-4" /> Tài khoản <strong>{user.roleName}</strong> đang xem Kho Số khung VIN ở chế độ <strong>Chỉ xem (Read-Only)</strong> để tư vấn khách hàng. Chỉ Ban Giám đốc / Quản trị Kho mới được thêm mới hoặc điều chỉnh trạng thái VIN.
              </div>
            )}

            <div className="luxury-card rounded-3xl p-5 overflow-x-auto">
              <table className="w-full text-xs text-left">
                <thead className="text-zinc-400 border-b border-white/10">
                  <tr><th className="py-2">Số khung VIN</th><th>Mẫu xe / Hệ truyền động</th><th>Showroom</th><th>Giá vốn</th><th>Giá bán</th><th>Biên gộp</th><th>Pin SoH</th><th>Trạng thái</th></tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {inventory.map((i) => (
                    <tr key={i.inventoryId}>
                      <td className="py-2.5 font-mono text-[#E2C08D] font-bold">{i.vinNumber}</td>
                      <td><div className="font-bold text-white">{i.modelName}</div><div className="text-[10px] text-zinc-400">{i.fuelType} • {i.exteriorColor}</div></td>
                      <td className="text-zinc-300">{i.showroomCity}</td>
                      <td className="text-zinc-400">{canEdit('VIN_INVENTORY') ? formatBillion(i.costPrice) : 'Ẩn theo Role'}</td>
                      <td className="text-white font-bold">{formatBillion(i.sellingPrice)}</td>
                      <td className="text-emerald-400 font-bold">{canEdit('VIN_INVENTORY') ? `+${formatBillion(i.margin)}` : '—'}</td>
                      <td className="text-cyan-400">{i.batterySoHPercent ? `${i.batterySoHPercent}%` : 'ICE'}</td>
                      <td>
                        <select
                          disabled={!canEdit('VIN_INVENTORY')}
                          value={i.status}
                          onChange={(e) => apiFetch(`/api/vehicles/inventory/${i.inventoryId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật trạng thái VIN!'); loadAll(); }).catch((err) => flash(err.message, false))}
                          className="px-2 py-1 rounded-lg bg-zinc-950 border border-white/15 text-white text-[11px] disabled:opacity-60"
                        >
                          {['ShowroomDisplay', 'InStock', 'TestDriveFleet', 'Reserved', 'Sold'].map((s) => <option key={s} value={s}>{s}</option>)}
                        </select>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* ==================== TAB 4: CRM AUTO-PRIORITY LEADS & QR TEST DRIVES ==================== */}
        {tab === 'crm' && (
          <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
            <div className="xl:col-span-7 luxury-card rounded-3xl p-5 space-y-3">
              <div className="flex items-center justify-between">
                <h3 className="font-display font-bold text-white text-sm">Phễu CRM Xếp hạng Tự động theo Điểm Auto-Priority</h3>
                <span className="text-[11px] text-zinc-400">Tự động ưu tiên VIP &amp; Ngân sách cao lên đầu</span>
              </div>
              <div className="space-y-2.5 text-xs">
                {leads.map((l) => (
                  <div key={l.leadId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-3">
                    <div className="space-y-1 max-w-xl">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className={`px-2 py-0.5 rounded-full border text-[10px] font-extrabold ${tierStyle(l.priorityTier || 'P2_HIGH')}`}>
                          {l.priorityTier || 'P2_HIGH'} • {l.priorityScore || 70}đ
                        </span>
                        <span className="font-mono text-[#E2C08D] font-bold">{l.leadCode}</span>
                        <span className="px-2 py-0.5 rounded bg-white/10 text-zinc-300 text-[10px] font-semibold">{l.sourceChannel}</span>
                        <span className="text-[11px] text-cyan-300">Phụ trách: <strong>{l.salesName}</strong></span>
                      </div>
                      <div className="font-bold text-white">{l.fullName} — {l.phone}</div>
                      <div className="text-zinc-400">Quan tâm: <strong className="text-zinc-200">{l.modelName}</strong> • {l.notes}</div>
                      {l.autoPriorityReason && (
                        <div className="text-[11px] text-[#E5C78E]">Chấm điểm tự động: {l.autoPriorityReason}</div>
                      )}
                    </div>
                    <select
                      disabled={!canEdit('CRM_PIPELINE')}
                      value={l.stage}
                      onChange={(e) => apiFetch(`/api/sales/leads/${l.leadId}/stage`, { method: 'PATCH', body: JSON.stringify({ stage: e.target.value }) }).then(() => { flash('Đã chuyển giai đoạn CRM!'); loadAll(); })}
                      className="px-2.5 py-1.5 rounded-xl bg-zinc-900 border border-[#D4AF37]/40 text-[#F3D9A4] font-bold text-[11px]"
                    >
                      {['New', 'Contacted', 'TestDriveScheduled', 'Negotiating', 'Won', 'Lost'].map((s) => <option key={s} value={s}>{s}</option>)}
                    </select>
                  </div>
                ))}

                {tradeIns.length > 0 && (
                  <div className="pt-4 border-t border-white/10 space-y-2">
                    <h4 className="font-bold text-[#F3D9A4] text-xs">Thẩm định &amp; Phê duyệt Hồ sơ Thu cũ Đổi mới (Trade-In)</h4>
                    {tradeIns.map((ti) => (
                      <div key={ti.tradeInId} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2 text-xs">
                        <div>
                          <div className="font-bold text-white">{ti.requestCode} — {ti.customerName}</div>
                          <div className="text-zinc-400">{ti.currentVehicleMake} {ti.currentVehicleModel} ({ti.manufactureYear}, {ti.odometerKm.toLocaleString()} km) → <strong className="text-emerald-400">{formatBillion(ti.estimatedValue)}</strong></div>
                        </div>
                        <div className="flex items-center gap-1.5">
                          <span className="px-2 py-0.5 rounded bg-white/10 text-[10px]">{ti.status}</span>
                          {ti.status === 'Pending' && canEdit('TRADE_IN') && (
                            <>
                              <button onClick={() => apiFetch(`/api/sales/trade-ins/${ti.tradeInId}/status`, { method: 'PATCH', body: JSON.stringify({ status: 'Approved' }) }).then(() => { flash('Đã phê duyệt định giá Thu cũ!'); loadAll(); })} className="px-2.5 py-1 rounded bg-emerald-600 text-white text-[10px] font-bold cursor-pointer">Phê duyệt</button>
                              <button onClick={() => apiFetch(`/api/sales/trade-ins/${ti.tradeInId}/status`, { method: 'PATCH', body: JSON.stringify({ status: 'Rejected' }) }).then(() => { flash('Đã từ chối hồ sơ!'); loadAll(); })} className="px-2.5 py-1 rounded bg-rose-600/40 text-rose-200 text-[10px] font-bold cursor-pointer">Từ chối</button>
                            </>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>

            <div className="xl:col-span-5 luxury-card rounded-3xl p-5 space-y-4">
              <h3 className="font-display font-bold text-white text-sm flex items-center gap-2"><QrCode className="w-4 h-4 text-emerald-400" /> Tiếp đón &amp; Quét Thẻ QR Lái thử tại Sảnh</h3>
              <div className="flex gap-2">
                <input value={qrInput} onChange={(e) => setQrInput(e.target.value.toUpperCase())} placeholder="Nhập mã QR (VD: AV-TD-QR8801)" className="flex-1 px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-xs font-mono text-white" />
                <button onClick={() => handleQrScan()} className="px-4 py-2 rounded-xl bg-emerald-500 text-zinc-950 font-bold text-xs cursor-pointer">Xác thực QR</button>
              </div>
              <div className="space-y-2 text-xs">
                {testDrives.map((t) => (
                  <div key={t.bookingId} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex justify-between items-center">
                    <div>
                      <div className="font-mono text-emerald-400 font-bold">{t.qrCodeToken} <span className="text-cyan-400">({t.sourcePlatform})</span></div>
                      <div className="text-white font-bold">{t.customerName} — {t.modelName}</div>
                      <div className="text-[11px] text-zinc-400">{t.showroomName} • {t.status}</div>
                    </div>
                    {t.status !== 'Completed' && (
                      <button onClick={() => handleQrScan(t.qrCodeToken)} className="px-2.5 py-1.5 rounded-lg bg-emerald-500/20 border border-emerald-500/40 text-emerald-300 font-bold cursor-pointer">
                        {t.status === 'Scheduled' ? 'Check-in' : 'Hoàn tất'}
                      </button>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* ==================== TAB 5: ORDERS & A4 CONTRACTS ==================== */}
        {tab === 'orders' && (
          <div className="luxury-card rounded-3xl p-5 overflow-x-auto space-y-4">
            <div className="flex justify-between items-center">
              <h3 className="font-display font-bold text-white">Quản lý Hợp đồng Đặt cọc Giữ VIN &amp; Giải ngân Ngân hàng</h3>
              <button onClick={() => downloadAuthFile('/api/enterprise/export/orders-csv', 'AutoVerse_Orders.csv')} className="px-3.5 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold cursor-pointer">Xuất Báo cáo CSV</button>
            </div>
            <table className="w-full text-xs text-left">
              <thead className="text-zinc-400 border-b border-white/10">
                <tr><th className="py-2">Số Hợp đồng</th><th>Khách hàng</th><th>Mẫu xe &amp; Số khung VIN</th><th>Phương thức</th><th>Giá lăn bánh</th><th>Hoa hồng Sales</th><th>Điều phối Hợp đồng</th></tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {orders.map((o) => (
                  <tr key={o.orderId}>
                    <td className="py-2.5 font-mono text-[#E2C08D] font-bold">{o.orderCode}<div className="text-[10px] text-cyan-400">{o.sourcePlatform}</div></td>
                    <td><div className="font-bold text-white">{o.customerName}</div><div className="text-[10px] text-zinc-400">{o.vipTier} VIP</div></td>
                    <td><div className="font-bold text-white">{o.modelName}</div><div className="text-[10px] font-mono text-zinc-400">{o.vinNumber}</div></td>
                    <td>{o.paymentType === 'Installment' ? `Trả góp ${o.loanTermMonths}T (${formatVnd(o.monthlyInstallment)}/T)` : 'Trả thẳng 100%'}</td>
                    <td className="font-bold text-white">{formatBillion(o.totalOnRoadPrice)}</td>
                    <td className="font-bold text-emerald-400">{formatVnd(o.salesCommissionAmount)}</td>
                    <td className="flex items-center gap-1.5 py-2">
                      <select
                        disabled={!canEdit('ORDERS_CONTRACT')}
                        value={o.status}
                        onChange={(e) => apiFetch(`/api/sales/orders/${o.orderId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật trạng thái hợp đồng & đồng bộ kho VIN!'); loadAll(); })}
                        className="px-2 py-1 rounded-lg bg-zinc-950 border border-white/15 text-white text-[11px]"
                      >
                        {['Deposited', 'ContractSigned', 'FinancingApproved', 'Delivered', 'Cancelled'].map((s) => <option key={s} value={s}>{s}</option>)}
                      </select>
                      <button onClick={() => setContractOrder(o)} className="px-2.5 py-1 rounded-lg bg-[#D4AF37]/20 border border-[#D4AF37]/40 text-[#F3D9A4] text-[10px] font-bold cursor-pointer">
                        In HĐ A4
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* ==================== TAB 6: SERVICE 5S, PARTS & EV SUPERCHARGERS ==================== */}
        {tab === 'service' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-7 luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display font-bold text-white text-sm">Lệnh Bảo dưỡng Xưởng Dịch vụ 5S &amp; Chẩn đoán Pin Cao áp</h3>
                {services.map((s) => (
                  <div key={s.serviceId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2 text-xs">
                    <div>
                      <div className="font-mono text-cyan-400 font-bold">{s.serviceCode} • {s.plateOrVin} ({s.fuelType})</div>
                      <div className="font-bold text-white">{s.vehicleName} — {s.serviceType}</div>
                      <div className="text-zinc-400">KH: {s.customerName} {s.batteryHealthSoH && <span className="text-emerald-400 font-bold">• SoH Pin: {s.batteryHealthSoH}%</span>} • Chi phí: {formatVnd(s.totalCost)}</div>
                    </div>
                    <select
                      disabled={!canEdit('SERVICE_CENTER')}
                      value={s.status}
                      onChange={(e) => apiFetch(`/api/servicecenter/appointments/${s.serviceId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật lệnh xưởng 5S!'); loadAll(); })}
                      className="px-2.5 py-1.5 rounded-xl bg-zinc-900 border border-white/15 text-white"
                    >
                      {['Booked', 'InService', 'QualityCheck', 'Completed', 'Cancelled'].map((st) => <option key={st} value={st}>{st}</option>)}
                    </select>
                  </div>
                ))}
              </div>

              <div className="xl:col-span-5 luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display font-bold text-white text-sm flex items-center gap-2"><BatteryCharging className="w-4 h-4 text-emerald-400" /> Điều hành Trạm Sạc Siêu nhanh 350kW</h3>
                {chargers.map((ch) => (
                  <div key={ch.stationId} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex justify-between items-center text-xs">
                    <div>
                      <div className="font-bold text-white">{ch.name}</div>
                      <div className="text-zinc-400">{ch.city} • {ch.powerKw}kW</div>
                    </div>
                    <select
                      disabled={!canEdit('EV_CHARGING')}
                      value={ch.status}
                      onChange={(e) => apiFetch(`/api/servicecenter/charging-stations/${ch.stationId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã đồng bộ trạng thái trụ sạc sang Web & Mobile App!'); loadAll(); })}
                      className="px-2 py-1 rounded-lg bg-zinc-900 border border-emerald-500/40 text-emerald-300 font-bold"
                    >
                      {['Available', 'Charging', 'Maintenance'].map((s) => <option key={s} value={s}>{s}</option>)}
                    </select>
                  </div>
                ))}
              </div>
            </div>

            <div className="luxury-card rounded-3xl p-5">
              <h3 className="font-display font-bold text-white text-sm mb-3">Kho Phụ tùng Chính hãng &amp; Vật tư Pin EV</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                {parts.map((p) => (
                  <div key={p.partId} className={`p-3.5 rounded-2xl bg-zinc-950 border flex justify-between items-center ${p.isLowStock ? 'border-rose-500/60' : 'border-white/10'}`}>
                    <div>
                      <div className="font-bold text-white">{p.name}</div>
                      <div className="text-zinc-400">{p.category} • {formatVnd(p.unitPrice)}</div>
                    </div>
                    <div className="text-right space-y-1">
                      <div className={`font-extrabold ${p.isLowStock ? 'text-rose-400' : 'text-emerald-400'}`}>Tồn: {p.stockQuantity}</div>
                      {canEdit('PARTS_STOCK') && (
                        <button onClick={() => apiFetch(`/api/servicecenter/parts/${p.partId}/restock`, { method: 'PATCH', body: JSON.stringify({ addQuantity: 15 }) }).then(() => { flash('Đã nhập bổ sung +15 phụ tùng!'); loadAll(); })} className="px-2 py-0.5 rounded bg-white/10 text-[10px] font-bold text-white cursor-pointer">+15 Nhập</button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* ==================== TAB 7: HR & COMMISSION PAYROLL ==================== */}
        {tab === 'hr' && hrData && (
          <div className="luxury-card rounded-3xl p-5 overflow-x-auto space-y-4">
            <h3 className="font-display font-bold text-white">Bảng Lương Nhân sự, KPI Doanh số &amp; Hoa hồng Bán xe Tự động</h3>
            <table className="w-full text-xs text-left">
              <thead className="text-zinc-400 border-b border-white/10">
                <tr><th className="py-2">Nhân sự</th><th>Phòng ban / Chức vụ</th><th>Lương cơ bản</th><th>Doanh số / KPI</th><th>Hoa hồng (%)</th><th>Tổng thực lĩnh</th><th className="text-right">Chấm công ca</th></tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {hrData.payroll.map((p: any) => (
                  <tr key={p.employeeId}>
                    <td className="py-2.5 font-bold text-white">{p.employeeCode} — {p.fullName}</td>
                    <td className="text-zinc-300">{p.role}<div className="text-[10px] text-zinc-500">{p.department}</div></td>
                    <td>{formatVnd(p.baseSalary)}</td>
                    <td className="font-bold text-cyan-400">{p.vehiclesSold} xe ({formatBillion(p.salesVolume)})</td>
                    <td className="font-bold text-[#E2C08D]">{formatVnd(p.commissionEarned)} ({p.commissionRate}%)</td>
                    <td className="font-extrabold text-emerald-400">{formatVnd(p.totalPay)}</td>
                    <td className="text-right space-x-1">
                      <button onClick={() => apiFetch('/api/enterprise/attendance', { method: 'POST', body: JSON.stringify({ employeeId: p.employeeId, action: 'checkin' }) }).then((r: any) => flash(r.message)).catch((e: any) => flash(e.message, false))} className="px-2.5 py-1 rounded bg-emerald-600/20 text-emerald-300 font-bold cursor-pointer">Vào ca</button>
                      <button onClick={() => apiFetch('/api/enterprise/attendance', { method: 'POST', body: JSON.stringify({ employeeId: p.employeeId, action: 'checkout' }) }).then((r: any) => flash(r.message)).catch((e: any) => flash(e.message, false))} className="px-2.5 py-1 rounded bg-indigo-600/20 text-indigo-300 font-bold cursor-pointer">Ra ca</button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* ==================== TAB 8: STAFF & ADMIN ACCOUNT MANAGEMENT ==================== */}
        {tab === 'staff' && staffData && (
          <div className="space-y-6">
            <div>
              <h2 className="font-display text-2xl font-extrabold text-white">Quản lý Tài khoản Nhân sự, Quản trị viên &amp; Phân cấp Chức danh</h2>
              <p className="text-xs text-zinc-400">Phân tách minh bạch 6 nhóm vai trò doanh nghiệp với phạm vi Quyền Xem (CanView) và Quyền Chỉnh sửa (CanEdit)</p>
            </div>

            {/* 6 Role Cards Summary */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5 text-xs">
              {staffData.roles.map((r: any) => (
                <div key={r.roleId} className="luxury-card rounded-2xl p-4 space-y-1.5">
                  <div className="flex items-center justify-between">
                    <span className="font-mono text-[11px] font-bold text-[#D4AF37]">{r.code}</span>
                    {r.isExecutive && <span className="px-2 py-0.5 rounded bg-[#D4AF37]/20 text-[#F3D9A4] text-[10px] font-bold">Cấp Điều hành</span>}
                  </div>
                  <div className="font-display font-bold text-white text-sm">{r.name}</div>
                  <div className="flex items-center justify-between text-[11px] text-zinc-400 pt-1">
                    <span>Phạm vi truy cập: <strong className="text-white">{r.canViewCount}/18 phân hệ</strong></span>
                    <span className="text-emerald-400 font-semibold">Quyền Sửa: {r.canEditCount} phân hệ</span>
                  </div>
                </div>
              ))}
            </div>

            {/* Create New Staff / Admin Account Form (Admin Only) */}
            {canEdit('STAFF_ACCOUNTS') ? (
              <form onSubmit={handleCreateEmployee} className="luxury-card rounded-3xl p-5 space-y-3 text-xs border-[#D4AF37]/30">
                <div className="font-display font-bold text-white text-sm flex items-center gap-2">
                  <Plus className="w-4 h-4 text-[#D4AF37]" /> Cấp mới Tài khoản Nhân viên / Quản trị viên
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                  <input required value={empName} onChange={(e) => setEmpName(e.target.value)} placeholder="Họ và tên nhân sự *" className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
                  <input type="email" required value={empEmail} onChange={(e) => setEmpEmail(e.target.value)} placeholder="Email công vụ (@autoverse.vn) *" className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
                  <input required value={empPhone} onChange={(e) => setEmpPhone(e.target.value)} placeholder="Số điện thoại *" className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
                  <input required value={empPassword} onChange={(e) => setEmpPassword(e.target.value)} placeholder="Mật khẩu khởi tạo *" className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white font-mono" />
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 items-center">
                  <select value={empRoleId} onChange={(e) => setEmpRoleId(Number(e.target.value))} className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-[#D4AF37]/40 text-[#F3D9A4] font-semibold">
                    {staffData.roles.map((r: any) => <option key={r.roleId} value={r.roleId}>Vai trò: {r.name}</option>)}
                  </select>
                  <select value={empDeptId} onChange={(e) => setEmpDeptId(Number(e.target.value))} className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white">
                    {staffData.departments.map((d: any) => <option key={d.departmentId} value={d.departmentId}>{d.name}</option>)}
                  </select>
                  <select value={empShowroomId} onChange={(e) => setEmpShowroomId(Number(e.target.value))} className="px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white">
                    {staffData.showrooms.map((s: any) => <option key={s.showroomId} value={s.showroomId}>{s.name}</option>)}
                  </select>
                  <button type="submit" className="py-2.5 rounded-xl gold-gradient text-zinc-950 font-extrabold cursor-pointer">
                    + Khởi tạo Tài khoản Nhân sự
                  </button>
                </div>
              </form>
            ) : (
              <div className="p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 text-amber-200 text-xs flex items-center gap-2">
                <Lock className="w-4 h-4" /> Chỉ <strong>Super Admin (CEO)</strong> mới có quyền tạo mới hoặc thay đổi cấp bậc phân quyền của tài khoản nhân sự.
              </div>
            )}

            {/* Staff Directory & Live Role Switcher Table */}
            <div className="luxury-card rounded-3xl p-5 overflow-x-auto">
              <table className="w-full text-xs text-left">
                <thead className="text-zinc-400 border-b border-white/10">
                  <tr>
                    <th className="py-2">Mã &amp; Họ tên</th>
                    <th>Email Đăng nhập</th>
                    <th>Chi nhánh / Phòng ban</th>
                    <th>Phạm vi Phân quyền Thực tế</th>
                    <th>Tải SLA</th>
                    <th>Chức danh / Vai trò</th>
                    <th>Trạng thái</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {staffData.employees.map((e: any) => (
                    <tr key={e.employeeId}>
                      <td className="py-3">
                        <div className="font-bold text-white">{e.fullName}</div>
                        <div className="text-[10px] font-mono text-[#D4AF37]">{e.employeeCode} • {e.phone}</div>
                      </td>
                      <td className="font-mono text-zinc-200">{e.email}</td>
                      <td>
                        <div className="text-zinc-200">{e.showroomName}</div>
                        <div className="text-[10px] text-zinc-500">{e.departmentName}</div>
                      </td>
                      <td className="max-w-xs">
                        <div className="text-emerald-400 font-semibold">{e.canEditModules} phân hệ Toàn quyền Sửa • {e.canViewModules - e.canEditModules} Chỉ xem</div>
                        <div className="text-[10px] text-zinc-500 truncate" title={e.editModuleNames.join(', ')}>
                          Sửa: {e.editModuleNames.slice(0, 4).join(', ')}{e.editModuleNames.length > 4 ? '...' : ''}
                        </div>
                      </td>
                      <td className="font-mono text-cyan-300 font-bold">{e.openQueueTasks} việc</td>
                      <td>
                        <select
                          disabled={!canEdit('STAFF_ACCOUNTS')}
                          value={e.roleId}
                          onChange={(ev) =>
                            apiFetch(`/api/enterprise/employees/${e.employeeId}`, {
                              method: 'PATCH',
                              body: JSON.stringify({
                                roleId: Number(ev.target.value),
                                departmentId: e.departmentId,
                                showroomId: e.showroomId,
                                salesTargetMonthly: e.salesTargetMonthly,
                                isActive: e.isActive,
                                newPassword: null,
                              }),
                            }).then((r: any) => { flash(r.message); loadAll(); }).catch((err) => flash(err.message, false))
                          }
                          className="px-2.5 py-1.5 rounded-xl bg-zinc-950 border border-[#D4AF37]/35 text-[#F3D9A4] font-semibold text-[11px] disabled:opacity-60"
                        >
                          {staffData.roles.map((r: any) => <option key={r.roleId} value={r.roleId}>{r.name}</option>)}
                        </select>
                      </td>
                      <td>
                        <button
                          disabled={!canEdit('STAFF_ACCOUNTS') || e.employeeCode === 'EMP001'}
                          onClick={() =>
                            apiFetch(`/api/enterprise/employees/${e.employeeId}`, {
                              method: 'PATCH',
                              body: JSON.stringify({
                                roleId: e.roleId,
                                departmentId: e.departmentId,
                                showroomId: e.showroomId,
                                salesTargetMonthly: e.salesTargetMonthly,
                                isActive: !e.isActive,
                                newPassword: null,
                              }),
                            }).then((r: any) => { flash(r.message); loadAll(); }).catch((err) => flash(err.message, false))
                          }
                          className={`px-2.5 py-1 rounded-lg text-[10px] font-bold cursor-pointer disabled:opacity-50 ${e.isActive ? 'bg-emerald-500/20 text-emerald-300' : 'bg-rose-500/20 text-rose-300'}`}
                        >
                          {e.isActive ? 'Hoạt động' : 'Đã khóa'}
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* ==================== TAB 9: AI COPILOT CONVERSATION LOGS ==================== */}
        {tab === 'ai' && aiLogs && (
          <div className="luxury-card rounded-3xl p-5 space-y-4">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><Bot className="w-5 h-5 text-[#D4AF37]" /> Nhật ký Tư vấn AI Concierge &amp; AI Điều hành (Web + Mobile + ERP)</h3>
            <div className="flex flex-wrap gap-2 text-xs">
              {aiLogs.byIntent.map((x: any) => (
                <span key={x.intent} className="px-3 py-1 rounded-full bg-zinc-950 border border-[#D4AF37]/30 text-[#F3D9A4] font-mono">{x.intent}: {x.count}</span>
              ))}
            </div>
            <div className="space-y-2.5 max-h-[540px] overflow-y-auto text-xs">
              {aiLogs.recentLogs.map((l: any) => (
                <div key={l.conversationId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 space-y-1">
                  <div className="flex justify-between text-[11px] text-zinc-400">
                    <span><strong className="text-white">{l.customerName}</strong> • Kênh: <strong className="text-cyan-400">{l.channel}</strong> • Intent: <code className="text-[#E2C08D]">{l.detectedIntent}</code></span>
                    <span>{new Date(l.createdAt).toLocaleString('vi-VN')}</span>
                  </div>
                  <div className="text-white font-semibold">Yêu cầu: {l.userMessage}</div>
                  <div className="text-zinc-400 line-clamp-2">Phản hồi AI: {l.aiResponse}</div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* ==================== TAB 10: DUAL-LEVEL RBAC MATRIX (VIEW/EDIT) + SETTINGS + AUDIT LOG ==================== */}
        {tab === 'admin' && rbac && (
          <div className="space-y-6">
            <div className="luxury-card rounded-3xl p-5 overflow-x-auto space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <h3 className="font-display font-bold text-white">Ma trận Phân quyền Động RBAC 2 Cấp độ (18 Phân hệ × 6 Vai trò)</h3>
                  <p className="text-[11px] text-zinc-400">Nhấp để luân chuyển 3 cấp độ cho từng ô: <strong className="text-zinc-500">Không quyền (—)</strong> → <strong className="text-cyan-300">Chỉ Xem (VIEW)</strong> → <strong className="text-emerald-400">Toàn quyền Xem &amp; Sửa (EDIT)</strong></p>
                </div>
              </div>

              <table className="w-full text-xs border-collapse">
                <thead className="bg-zinc-950 text-zinc-300">
                  <tr>
                    <th className="p-2.5 border border-white/10 text-left">Phân hệ Nghiệp vụ</th>
                    {rbac.roles.map((r: any) => <th key={r.roleId} className="p-2.5 border border-white/10 text-center">{r.name}</th>)}
                  </tr>
                </thead>
                <tbody>
                  {rbac.features.map((f: any) => (
                    <tr key={f.featureId} className="hover:bg-white/[0.02]">
                      <td className="p-2 border border-white/10 font-semibold text-white">
                        {f.nameVi} <span className="text-[10px] text-zinc-500 font-mono">({f.code})</span>
                      </td>
                      {rbac.roles.map((r: any) => {
                        const perm = rbac.permissions.find((p: any) => p.roleId === r.roleId && p.featureId === f.featureId);
                        const isLockedAdmin = r.code === 'ADMIN' && (f.code === 'ADMIN_SYSTEM' || f.code === 'STAFF_ACCOUNTS');
                        const mode: 'NONE' | 'VIEW' | 'EDIT' = perm?.canEdit ? 'EDIT' : perm?.canView ? 'VIEW' : 'NONE';
                        const cycleNext = () => {
                          if (!canEdit('ADMIN_SYSTEM') || isLockedAdmin) return;
                          if (mode === 'NONE') updateRbacCell(r.roleId, f.featureId, true, false);
                          else if (mode === 'VIEW') updateRbacCell(r.roleId, f.featureId, true, true);
                          else updateRbacCell(r.roleId, f.featureId, false, false);
                        };
                        return (
                          <td key={r.roleId} className="p-1.5 border border-white/10 text-center">
                            <button
                              disabled={!canEdit('ADMIN_SYSTEM') || isLockedAdmin}
                              onClick={cycleNext}
                              className={`px-2.5 py-1 rounded-lg text-[10px] font-extrabold transition cursor-pointer disabled:opacity-60 ${
                                mode === 'EDIT'
                                  ? 'bg-emerald-500/20 border border-emerald-500/40 text-emerald-300'
                                  : mode === 'VIEW'
                                  ? 'bg-cyan-500/15 border border-cyan-500/35 text-cyan-300'
                                  : 'bg-zinc-950 border border-white/5 text-zinc-600'
                              }`}
                            >
                              {mode === 'EDIT' ? 'XEM + SỬA' : mode === 'VIEW' ? 'CHỈ XEM' : '—'}
                            </button>
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-7 luxury-card rounded-3xl p-5 space-y-2.5 text-xs">
                <h3 className="font-display font-bold text-white text-sm">Tham số Vận hành Động (TCO, Lãi suất, SLA P1, Gemini API Key)</h3>
                {settings.map((s) => (
                  <div key={s.settingKey} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2">
                    <div>
                      <div className="font-mono font-bold text-[#E2C08D]">{s.settingKey}</div>
                      <div className="text-[11px] text-zinc-400">{s.description}</div>
                    </div>
                    <input
                      disabled={!canEdit('ADMIN_SYSTEM')}
                      defaultValue={s.settingValue}
                      onBlur={(e) => {
                        if (e.target.value !== s.settingValue) {
                          apiFetch('/api/enterprise/settings', { method: 'PUT', body: JSON.stringify({ settingKey: s.settingKey, settingValue: e.target.value }) })
                            .then(() => { flash(`Đã lưu tham số ${s.settingKey}`); loadAll(); })
                            .catch((err) => flash(err.message, false));
                        }
                      }}
                      className="w-48 px-2.5 py-1.5 rounded-lg bg-zinc-900 border border-white/15 text-white text-right font-mono disabled:opacity-60"
                    />
                  </div>
                ))}
              </div>

              <div className="xl:col-span-5 luxury-card rounded-3xl p-5 space-y-4">
                <h3 className="font-display font-bold text-white text-sm flex items-center gap-2"><Database className="w-4 h-4 text-emerald-400" /> Sao lưu Toàn diện 28 Bảng &amp; Khuyến mãi</h3>
                <button onClick={() => downloadAuthFile('/api/enterprise/backup/export', 'AutoVerseDB_28Tables_Backup.json')} className="w-full py-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold cursor-pointer">
                  Xuất Bản Sao lưu JSON (28 Bảng 3NF)
                </button>

                <div className="pt-3 border-t border-white/10 space-y-2 text-xs">
                  <div className="font-bold text-white">Chiến dịch Ưu đãi &amp; Mã Đặc quyền ({promos.length})</div>
                  {canEdit('PROMOTIONS') && (
                    <>
                      <div className="flex gap-1.5">
                        <input value={newPromoCode} onChange={(e) => setNewPromoCode(e.target.value.toUpperCase())} placeholder="MÃ (VD: VIP2027)" className="w-28 px-2 py-1.5 rounded-lg bg-zinc-950 border border-white/10 text-white font-mono" />
                        <input value={newPromoTitle} onChange={(e) => setNewPromoTitle(e.target.value)} placeholder="Tên chiến dịch" className="flex-1 px-2 py-1.5 rounded-lg bg-zinc-950 border border-white/10 text-white" />
                      </div>
                      <div className="flex gap-1.5">
                        <input type="number" value={newPromoAmount} onChange={(e) => setNewPromoAmount(e.target.value)} className="flex-1 px-2 py-1.5 rounded-lg bg-zinc-950 border border-white/10 text-white" />
                        <button
                          onClick={async () => {
                            if (!newPromoCode || !newPromoTitle) return;
                            try {
                              await apiFetch('/api/enterprise/promotions', {
                                method: 'POST',
                                body: JSON.stringify({ code: newPromoCode, title: newPromoTitle, description: 'Ưu đãi chính hãng AutoVerse', applicableFuelType: 'All', discountAmount: Number(newPromoAmount), discountPercent: 0, startDate: new Date().toISOString(), endDate: new Date(Date.now() + 30 * 86400000).toISOString() }),
                              });
                              setNewPromoCode(''); setNewPromoTitle(''); flash('Đã phát hành mã khuyến mãi mới!'); loadAll();
                            } catch (err: any) { flash(err.message, false); }
                          }}
                          className="px-3 py-1.5 rounded-lg gold-gradient text-zinc-950 font-bold cursor-pointer"
                        >
                          + Phát hành
                        </button>
                      </div>
                    </>
                  )}
                  <div className="space-y-1 max-h-40 overflow-y-auto">
                    {promos.map((p) => (
                      <div key={p.promotionId} className="p-2 rounded-lg bg-zinc-950 border border-white/10 flex justify-between items-center">
                        <span><code className="text-[#E2C08D] font-bold">{p.code}</code> — {p.title}</span>
                        <button
                          disabled={!canEdit('PROMOTIONS')}
                          onClick={() => apiFetch(`/api/enterprise/promotions/${p.promotionId}/toggle`, { method: 'PATCH' }).then(loadAll)}
                          className={`px-2 py-0.5 rounded text-[10px] font-bold cursor-pointer ${p.isActive ? 'bg-emerald-500/20 text-emerald-300' : 'bg-zinc-800 text-zinc-500'}`}
                        >
                          {p.isActive ? 'Hiệu lực' : 'Tạm dừng'}
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            {/* System Audit Logs */}
            {autoOps?.auditLogs && (
              <div className="luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display font-bold text-white text-sm">Nhật ký Kiểm toán Bảo mật &amp; Thao tác Phân quyền (`SystemAuditLogs`)</h3>
                <div className="space-y-2 max-h-64 overflow-y-auto text-xs">
                  {autoOps.auditLogs.map((a: any) => (
                    <div key={a.auditId} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex flex-wrap items-center justify-between gap-2">
                      <div>
                        <span className="px-2 py-0.5 rounded bg-[#D4AF37]/15 text-[#F3D9A4] font-mono text-[10px] font-bold mr-2">{a.actorRole}</span>
                        <strong className="text-white">{a.actorName}</strong>
                        <span className="text-zinc-500 mx-1.5">•</span>
                        <code className="text-cyan-300">{a.actionCode}</code>
                        <div className="text-zinc-400 mt-0.5">{a.summary}</div>
                      </div>
                      <div className="text-[11px] text-zinc-500 font-mono">{new Date(a.createdAt).toLocaleString('vi-VN')}</div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {/* MODAL IN HỢP ĐỒNG MUA BÁN XE CHUẨN A4 */}
        {contractOrder && (
          <div className="fixed inset-0 z-50 bg-black/85 flex items-center justify-center p-4 overflow-y-auto">
            <div className="bg-white text-zinc-900 rounded-2xl max-w-2xl w-full p-8 space-y-5 shadow-2xl my-auto">
              <div className="text-center border-b border-zinc-300 pb-4">
                <div className="text-xs font-bold uppercase tracking-widest">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div>
                <div className="text-xs font-semibold">Độc lập – Tự do – Hạnh phúc</div>
                <h2 className="font-display text-xl font-extrabold mt-3">HỢP ĐỒNG ĐẶT CỌC &amp; MUA BÁN XE Ô TÔ</h2>
                <div className="text-xs text-zinc-600">Số hợp đồng: <strong>{contractOrder.orderCode}</strong> • Ngày lập: {new Date(contractOrder.createdAt).toLocaleDateString('vi-VN')}</div>
              </div>
              <div className="grid grid-cols-2 gap-4 text-xs">
                <div className="p-3 bg-zinc-50 rounded-xl border border-zinc-200">
                  <div className="font-bold uppercase text-zinc-500">Bên Bán (AutoVerse Atelier)</div>
                  <div className="font-bold mt-1">CÔNG TY CP TẬP ĐOÀN AUTOVERSE VIETNAM</div>
                  <div>88 Đồng Khởi, Quận 1, TP. Hồ Chí Minh</div>
                  <div>Chuyên viên phụ trách: {contractOrder.salesName}</div>
                </div>
                <div className="p-3 bg-zinc-50 rounded-xl border border-zinc-200">
                  <div className="font-bold uppercase text-zinc-500">Bên Mua (Khách hàng)</div>
                  <div className="font-bold mt-1">{contractOrder.customerName}</div>
                  <div>Điện thoại: {contractOrder.customerPhone}</div>
                  <div>Hạng thành viên: {contractOrder.vipTier} VIP • Kênh: {contractOrder.sourcePlatform}</div>
                </div>
              </div>
              <table className="w-full text-xs border border-zinc-300">
                <tbody>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50 w-44">Dòng xe / Hệ truyền động</td><td className="p-2 font-bold">{contractOrder.modelName} ({contractOrder.fuelType})</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Số khung (VIN)</td><td className="p-2 font-mono font-bold">{contractOrder.vinNumber} • Màu: {contractOrder.exteriorColor}</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Giá xe &amp; Tùy chọn</td><td className="p-2">{formatVnd(contractOrder.vehicleBasePrice + contractOrder.optionsPrice)}</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Ưu đãi / Thuế trước bạ</td><td className="p-2">Giảm: -{formatVnd(contractOrder.discountAmount)} | Trước bạ: {formatVnd(contractOrder.registrationTax)}</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Tổng giá lăn bánh</td><td className="p-2 font-extrabold text-sm">{formatVnd(contractOrder.totalOnRoadPrice)}</td></tr>
                  <tr><td className="p-2 font-semibold bg-zinc-50">Tiền đặt cọc / Phương thức</td><td className="p-2 font-bold">{formatVnd(contractOrder.depositAmount)} ({contractOrder.paymentType === 'Installment' ? `Trả góp ${contractOrder.loanTermMonths} tháng` : 'Trả thẳng 100%'})</td></tr>
                </tbody>
              </table>
              <div className="grid grid-cols-2 text-center text-xs pt-6 pb-4">
                <div><strong>ĐẠI DIỆN BÊN BÁN</strong><div className="text-zinc-400 mt-10">(Ký, đóng dấu pháp nhân)</div></div>
                <div><strong>ĐẠI DIỆN BÊN MUA</strong><div className="text-zinc-400 mt-10">(Ký, ghi rõ họ tên)</div></div>
              </div>
              <div className="flex justify-end gap-2 pt-4 border-t border-zinc-200 no-print">
                <button onClick={() => window.print()} className="px-4 py-2 rounded-xl bg-zinc-900 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                  <Printer className="w-4 h-4" /> In Hợp đồng A4
                </button>
                <button onClick={() => setContractOrder(null)} className="px-4 py-2 rounded-xl bg-zinc-200 text-zinc-800 text-xs font-bold cursor-pointer">Đóng</button>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
};
