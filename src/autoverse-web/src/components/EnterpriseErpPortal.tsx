import React, { useEffect, useState, useCallback } from 'react';
import {
  LayoutDashboard, Car, Users, FileText, Wrench, BatteryCharging, UserCheck, Bot, Shield, Download, Printer, Smartphone, Plus, CheckCircle2, QrCode, Database,
} from 'lucide-react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';
import { apiFetch, downloadAuthFile, formatBillion, formatVnd, type AuthUser } from '../api';

type ErpTab = 'bi' | 'inventory' | 'crm' | 'orders' | 'service' | 'hr' | 'ai' | 'admin';

export const EnterpriseErpPortal: React.FC<{ user: AuthUser; refreshTrigger: number; onBackToShowroom: () => void }> = ({
  user, refreshTrigger, onBackToShowroom,
}) => {
  const [tab, setTab] = useState<ErpTab>('bi');
  const [dash, setDash] = useState<any>(null);
  const [inventory, setInventory] = useState<any[]>([]);
  const [models, setModels] = useState<any[]>([]);
  const [leads, setLeads] = useState<any[]>([]);
  const [testDrives, setTestDrives] = useState<any[]>([]);
  const [orders, setOrders] = useState<any[]>([]);
  const [tradeIns, setTradeIns] = useState<any[]>([]);
  const [promos, setPromos] = useState<any[]>([]);
  const [contractOrder, setContractOrder] = useState<any | null>(null);
  const [newPromoCode, setNewPromoCode] = useState('');
  const [newPromoTitle, setNewPromoTitle] = useState('');
  const [newPromoAmount, setNewPromoAmount] = useState('30000000');
  const [services, setServices] = useState<any[]>([]);
  const [parts, setParts] = useState<any[]>([]);
  const [chargers, setChargers] = useState<any[]>([]);
  const [hrData, setHrData] = useState<any>(null);
  const [aiLogs, setAiLogs] = useState<any>(null);
  const [rbac, setRbac] = useState<any>(null);
  const [settings, setSettings] = useState<any[]>([]);
  const [toast, setToast] = useState('');

  // Form add VIN
  const [newVin, setNewVin] = useState('');
  const [newVinModel, setNewVinModel] = useState(1);
  const [newVinColor, setNewVinColor] = useState('Obsidian Black');
  const [qrInput, setQrInput] = useState('');

  const flash = (m: string) => { setToast(m); setTimeout(() => setToast(''), 3500); };

  const loadAll = useCallback(async () => {
    try {
      const [d, inv, md, ld, td, od, ti, pr, sv, pt, ch, hr, ai, rb, st] = await Promise.all([
        apiFetch('/api/enterprise/dashboard'),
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
      setDash(d); setInventory(inv); setModels(md); setLeads(ld); setTestDrives(td);
      setOrders(od); setTradeIns(ti); setPromos(pr); setServices(sv); setParts(pt); setChargers(ch); setHrData(hr);
      setAiLogs(ai); setRbac(rb); setSettings(st);
    } catch (e) { console.error(e); }
  }, []);

  useEffect(() => { loadAll(); }, [loadAll, refreshTrigger]);

  const permSet = new Set(user.permissions.map((p) => p.featureCode));
  const allTabs: { id: ErpTab; label: string; icon: React.ReactNode; req?: string }[] = [
    { id: 'bi', label: 'Trung tâm BI', icon: <LayoutDashboard className="w-4 h-4" />, req: 'BI_DASHBOARD' },
    { id: 'inventory', label: 'Kho xe VIN', icon: <Car className="w-4 h-4" />, req: 'VIN_INVENTORY' },
    { id: 'crm', label: 'CRM & Lái thử QR', icon: <Users className="w-4 h-4" />, req: 'CRM_PIPELINE' },
    { id: 'orders', label: 'Hợp đồng & Trả góp', icon: <FileText className="w-4 h-4" />, req: 'ORDERS_CONTRACT' },
    { id: 'service', label: 'Xưởng 5S & Sạc EV', icon: <Wrench className="w-4 h-4" />, req: 'SERVICE_CENTER' },
    { id: 'hr', label: 'Nhân sự & Hoa hồng', icon: <UserCheck className="w-4 h-4" />, req: 'HR_COMMISSION' },
    { id: 'ai', label: 'Phân tích AI Copilot', icon: <Bot className="w-4 h-4" />, req: 'AI_ANALYTICS' },
    { id: 'admin', label: 'RBAC, AI Key & Backup', icon: <Shield className="w-4 h-4" />, req: 'ADMIN_SYSTEM' },
  ];
  const visibleTabs = allTabs.filter((x) => !x.req || permSet.size === 0 || permSet.has(x.req));

  const handleAddVin = async (e: React.FormEvent) => {
    e.preventDefault();
    const md = models.find((m) => m.modelId === newVinModel);
    await apiFetch('/api/vehicles/inventory', {
      method: 'POST',
      body: JSON.stringify({
        vinNumber: newVin,
        modelId: newVinModel,
        showroomId: 1,
        exteriorColor: newVinColor,
        interiorTrim: 'Da Nappa Cao Cấp',
        manufactureYear: 2026,
        costPrice: Math.round((md?.basePrice || 1500000000) * 0.85),
        sellingPrice: md?.basePrice || 1500000000,
        status: 'ShowroomDisplay',
      }),
    });
    setNewVin('');
    flash('Đã nhập xe mới theo số khung VIN & đồng bộ sang Showroom!');
    loadAll();
  };

  const handleQrScan = async (token?: string) => {
    const code = (token ?? qrInput).trim();
    if (!code) return;
    try {
      const res = await apiFetch('/api/sales/test-drives/qr-checkin', { method: 'POST', body: JSON.stringify({ qrToken: code }) });
      flash(res.message);
      setQrInput('');
      loadAll();
    } catch (err: any) { flash(err.message); }
  };

  const toggleRbac = async (roleId: number, featureId: number, current: boolean) => {
    await apiFetch('/api/enterprise/rbac', {
      method: 'PUT',
      body: JSON.stringify({ roleId, featureId, canView: !current, canEdit: !current }),
    });
    flash('Đã lưu Ma trận Phân quyền RBAC vào SQL Server!');
    loadAll();
  };

  return (
    <div className="min-h-screen flex bg-[#09090B]">
      {/* Enterprise Sidebar */}
      <aside className="w-64 shrink-0 bg-[#111114] border-r border-white/10 p-4 flex flex-col justify-between no-print">
        <div className="space-y-5">
          <div className="px-2">
            <div className="text-[10px] uppercase tracking-[0.2em] text-[#E2C08D] font-bold">Enterprise DMS / ERP</div>
            <div className="font-display text-lg font-extrabold text-white">AutoVerse OS</div>
          </div>

          <nav className="space-y-1">
            {visibleTabs.map((t) => (
              <button
                key={t.id}
                onClick={() => setTab(t.id)}
                className={`w-full flex items-center gap-2.5 px-3 py-2.5 rounded-xl text-xs font-semibold transition cursor-pointer ${
                  tab === t.id ? 'gold-gradient text-zinc-950 font-bold' : 'text-zinc-400 hover:bg-white/5 hover:text-white'
                }`}
              >
                {t.icon} {t.label}
              </button>
            ))}
          </nav>
        </div>

        <div className="space-y-2 border-t border-white/10 pt-4">
          <div className="px-2 text-xs">
            <div className="font-bold text-white">{user.fullName}</div>
            <div className="text-[11px] text-[#E2C08D]">{user.roleName}</div>
          </div>
          <button onClick={onBackToShowroom} className="w-full py-2 rounded-xl bg-zinc-900 border border-white/10 text-xs font-semibold text-zinc-200 hover:bg-zinc-800 cursor-pointer">
            ← Xem Giao diện Showroom
          </button>
        </div>
      </aside>

      {/* Main Workspace */}
      <main className="flex-1 p-6 max-w-[1600px] mx-auto w-full space-y-6 overflow-x-hidden">
        {toast && (
          <div className="p-3 rounded-xl bg-emerald-500/15 border border-emerald-500/40 text-emerald-300 text-xs font-bold flex items-center gap-2 no-print">
            <CheckCircle2 className="w-4 h-4" /> {toast}
          </div>
        )}

        {/* TAB 1: BI COMMAND CENTER */}
        {tab === 'bi' && dash && (
          <div className="space-y-6">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="font-display text-2xl font-extrabold text-white">Trung tâm Điều hành Doanh nghiệp (Executive BI)</h2>
                <p className="text-xs text-zinc-400">Dữ liệu đồng bộ thời gian thực từ Web Showroom, Mobile App & 3 Chi nhánh Showroom 5S</p>
              </div>
              <div className="flex gap-2 no-print">
                <button onClick={() => downloadAuthFile('/api/enterprise/export/orders-csv', 'AutoVerse_Sales_Report.csv')} className="px-4 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                  <Download className="w-4 h-4" /> Xuất CSV Doanh thu
                </button>
                <button onClick={() => window.print()} className="px-4 py-2 rounded-xl bg-zinc-800 border border-white/10 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                  <Printer className="w-4 h-4" /> In Báo cáo A4
                </button>
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400">Tổng Doanh thu Doanh nghiệp</div>
                <div className="font-display text-2xl font-extrabold text-[#F3D9A4] mt-1">{formatBillion(dash.kpis.totalRevenue)}</div>
                <div className="text-[11px] text-emerald-400 mt-1">Lợi nhuận gộp: {formatBillion(dash.kpis.grossProfit)}</div>
              </div>
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400">Tồn kho Xe thực tế (VIN)</div>
                <div className="font-display text-2xl font-extrabold text-white mt-1">{dash.kpis.availableVins} / {dash.kpis.totalVins} xe</div>
                <div className="text-[11px] text-emerald-400 mt-1">Trong đó Xe Điện EV: {dash.kpis.evVins} VIN</div>
              </div>
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400 flex items-center gap-1"><Smartphone className="w-3.5 h-3.5 text-cyan-400" /> Giao dịch đồng bộ Mobile App</div>
                <div className="font-display text-2xl font-extrabold text-cyan-400 mt-1">{dash.kpis.mobileSyncCount}</div>
                <div className="text-[11px] text-zinc-400 mt-1">Phiên tư vấn AI Copilot: {dash.kpis.aiChatsCount}</div>
              </div>
              <div className="luxury-card rounded-2xl p-5">
                <div className="text-xs text-zinc-400">CRM Leads & Xưởng 5S</div>
                <div className="font-display text-2xl font-extrabold text-white mt-1">{dash.kpis.activeLeads} Leads</div>
                <div className="text-[11px] text-rose-400 mt-1">Phụ tùng sắp hết kho: {dash.kpis.lowStockPartsCount} mục</div>
              </div>
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-7 luxury-card rounded-3xl p-5">
                <h3 className="font-display text-sm font-bold text-white mb-4">Doanh thu & Lợi nhuận theo Loại Nhiên liệu (EV vs Hybrid vs Petrol)</h3>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={dash.byFuelType}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#27272A" />
                      <XAxis dataKey="fuelType" stroke="#a1a1aa" fontSize={12} />
                      <YAxis stroke="#a1a1aa" fontSize={11} tickFormatter={(v) => `${(v / 1e9).toFixed(1)}B`} />
                      <Tooltip contentStyle={{ backgroundColor: '#111114', border: '1px solid #3f3f46', borderRadius: 12, fontSize: 12 }} formatter={(v: any) => formatVnd(Number(v))} />
                      <Bar dataKey="revenue" name="Doanh thu" fill="#E2C08D" radius={[6, 6, 0, 0]} />
                      <Bar dataKey="profit" name="Lợi nhuận gộp" fill="#10b981" radius={[6, 6, 0, 0]} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>

              <div className="xl:col-span-5 luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display text-sm font-bold text-white">Đơn hàng Mới nhất (Web & Mobile App Realtime)</h3>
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

        {/* TAB 2: VIN FLEET INVENTORY */}
        {tab === 'inventory' && (
          <div className="space-y-5">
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
                <Plus className="w-4 h-4" /> Nhập xe VIN vào Showroom (Sync Realtime)
              </button>
            </form>

            <div className="luxury-card rounded-3xl p-5 overflow-x-auto">
              <table className="w-full text-xs text-left">
                <thead className="text-zinc-400 border-b border-white/10">
                  <tr><th className="py-2">Số khung VIN</th><th>Mẫu xe / Nhiên liệu</th><th>Showroom</th><th>Giá vốn</th><th>Giá bán</th><th>Biên LN</th><th>Pin SoH</th><th>Trạng thái</th></tr>
                </thead>
                <tbody className="divide-y divide-white/5">
                  {inventory.map((i) => (
                    <tr key={i.inventoryId}>
                      <td className="py-2.5 font-mono text-[#E2C08D] font-bold">{i.vinNumber}</td>
                      <td><div className="font-bold text-white">{i.modelName}</div><div className="text-[10px] text-zinc-400">{i.fuelType} • {i.exteriorColor}</div></td>
                      <td className="text-zinc-300">{i.showroomCity}</td>
                      <td className="text-zinc-400">{formatBillion(i.costPrice)}</td>
                      <td className="text-white font-bold">{formatBillion(i.sellingPrice)}</td>
                      <td className="text-emerald-400 font-bold">+{formatBillion(i.margin)}</td>
                      <td className="text-cyan-400">{i.batterySoHPercent ? `${i.batterySoHPercent}%` : 'ICE'}</td>
                      <td>
                        <select
                          value={i.status}
                          onChange={(e) => apiFetch(`/api/vehicles/inventory/${i.inventoryId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật trạng thái VIN!'); loadAll(); })}
                          className="px-2 py-1 rounded-lg bg-zinc-950 border border-white/15 text-white text-[11px]"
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

        {/* TAB 3: CRM LEADS & TEST DRIVE QR CHECK-IN */}
        {tab === 'crm' && (
          <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
            <div className="xl:col-span-7 luxury-card rounded-3xl p-5 space-y-3">
              <h3 className="font-display font-bold text-white text-sm">Phễu CRM Khách hàng Tiềm năng (Web / Mobile App / AI Copilot)</h3>
              <div className="space-y-2.5 text-xs">
                {leads.map((l) => (
                  <div key={l.leadId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2">
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="font-mono text-[#E2C08D] font-bold">{l.leadCode}</span>
                        <span className="px-2 py-0.5 rounded bg-indigo-500/20 text-indigo-300 text-[10px] font-bold">{l.sourceChannel}</span>
                      </div>
                      <div className="font-bold text-white mt-0.5">{l.fullName} — {l.phone}</div>
                      <div className="text-zinc-400">Quan tâm: <strong className="text-zinc-200">{l.modelName}</strong> • {l.notes}</div>
                    </div>
                    <select
                      value={l.stage}
                      onChange={(e) => apiFetch(`/api/sales/leads/${l.leadId}/stage`, { method: 'PATCH', body: JSON.stringify({ stage: e.target.value }) }).then(() => { flash('Đã chuyển giai đoạn CRM!'); loadAll(); })}
                      className="px-2.5 py-1.5 rounded-xl bg-zinc-900 border border-[#E2C08D]/40 text-[#F3D9A4] font-bold text-[11px]"
                    >
                      {['New', 'Contacted', 'TestDriveScheduled', 'Negotiating', 'Won', 'Lost'].map((s) => <option key={s} value={s}>{s}</option>)}
                    </select>
                  </div>
                ))}
                {tradeIns.length > 0 && (
                  <div className="pt-4 border-t border-white/10 space-y-2">
                    <h4 className="font-bold text-[#F3D9A4] text-xs">Hồ sơ Duyệt Thu cũ Đổi mới (Trade-In)</h4>
                    {tradeIns.map((ti) => (
                      <div key={ti.tradeInId} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2 text-xs">
                        <div>
                          <div className="font-bold text-white">{ti.requestCode} — {ti.customerName}</div>
                          <div className="text-zinc-400">{ti.currentVehicleMake} {ti.currentVehicleModel} ({ti.manufactureYear}, {ti.odometerKm.toLocaleString()} km) → <strong className="text-emerald-400">{formatBillion(ti.estimatedValue)}</strong></div>
                        </div>
                        <div className="flex items-center gap-1.5">
                          <span className="px-2 py-0.5 rounded bg-white/10 text-[10px]">{ti.status}</span>
                          {ti.status === 'Pending' && (
                            <>
                              <button onClick={() => apiFetch(`/api/sales/trade-ins/${ti.tradeInId}/status`, { method: 'PATCH', body: JSON.stringify({ status: 'Approved' }) }).then(() => { flash('Đã duyệt định giá Thu cũ!'); loadAll(); })} className="px-2 py-1 rounded bg-emerald-600 text-white text-[10px] font-bold cursor-pointer">Duyệt</button>
                              <button onClick={() => apiFetch(`/api/sales/trade-ins/${ti.tradeInId}/status`, { method: 'PATCH', body: JSON.stringify({ status: 'Rejected' }) }).then(() => { flash('Đã từ chối hồ sơ!'); loadAll(); })} className="px-2 py-1 rounded bg-rose-600/40 text-rose-200 text-[10px] font-bold cursor-pointer">Từ chối</button>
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
              <h3 className="font-display font-bold text-white text-sm flex items-center gap-2"><QrCode className="w-4 h-4 text-emerald-400" /> Check-in QR Lái thử Showroom</h3>
              <div className="flex gap-2">
                <input value={qrInput} onChange={(e) => setQrInput(e.target.value.toUpperCase())} placeholder="Nhập mã QR (VD: AV-TD-QR8801)" className="flex-1 px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-xs font-mono text-white" />
                <button onClick={() => handleQrScan()} className="px-4 py-2 rounded-xl bg-emerald-500 text-zinc-950 font-bold text-xs cursor-pointer">Check-in</button>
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

        {/* TAB 4: ORDERS & CONTRACTS */}
        {tab === 'orders' && (
          <div className="luxury-card rounded-3xl p-5 overflow-x-auto space-y-4">
            <div className="flex justify-between items-center">
              <h3 className="font-display font-bold text-white">Quản lý Đơn Đặt cọc, Hợp đồng & Trả góp Ngân hàng</h3>
              <button onClick={() => downloadAuthFile('/api/enterprise/export/orders-csv', 'AutoVerse_Orders.csv')} className="px-3.5 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold cursor-pointer">Xuất CSV Excel</button>
            </div>
            <table className="w-full text-xs text-left">
              <thead className="text-zinc-400 border-b border-white/10">
                <tr><th className="py-2">Mã Đơn / Kênh</th><th>Khách hàng</th><th>Xe & Số VIN</th><th>Thanh toán</th><th>Tổng lăn bánh</th><th>Hoa hồng Sales</th><th>Trạng thái Hợp đồng</th></tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {orders.map((o) => (
                  <tr key={o.orderId}>
                    <td className="py-2.5 font-mono text-[#E2C08D] font-bold">{o.orderCode}<div className="text-[10px] text-cyan-400">{o.sourcePlatform}</div></td>
                    <td><div className="font-bold text-white">{o.customerName}</div><div className="text-[10px] text-zinc-400">{o.vipTier}</div></td>
                    <td><div className="font-bold text-white">{o.modelName}</div><div className="text-[10px] font-mono text-zinc-400">{o.vinNumber}</div></td>
                    <td>{o.paymentType === 'Installment' ? `Trả góp ${o.loanTermMonths}T (${formatVnd(o.monthlyInstallment)}/T)` : 'Trả thẳng 100%'}</td>
                    <td className="font-bold text-white">{formatBillion(o.totalOnRoadPrice)}</td>
                    <td className="font-bold text-emerald-400">{formatVnd(o.salesCommissionAmount)}</td>
                    <td className="flex items-center gap-1.5 py-2">
                      <select
                        value={o.status}
                        onChange={(e) => apiFetch(`/api/sales/orders/${o.orderId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật trạng thái hợp đồng & đồng bộ VIN!'); loadAll(); })}
                        className="px-2 py-1 rounded-lg bg-zinc-950 border border-white/15 text-white text-[11px]"
                      >
                        {['Deposited', 'ContractSigned', 'FinancingApproved', 'Delivered', 'Cancelled'].map((s) => <option key={s} value={s}>{s}</option>)}
                      </select>
                      <button onClick={() => setContractOrder(o)} className="px-2 py-1 rounded-lg bg-[#E2C08D]/20 border border-[#E2C08D]/40 text-[#F3D9A4] text-[10px] font-bold cursor-pointer">
                        In HĐ A4
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* TAB 5: SERVICE CENTER, PARTS & EV SUPERCHARGERS */}
        {tab === 'service' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-7 luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display font-bold text-white text-sm">Lệnh Sửa chữa & Bảo dưỡng Xưởng 5S (Xe Xăng & Pin EV)</h3>
                {services.map((s) => (
                  <div key={s.serviceId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2 text-xs">
                    <div>
                      <div className="font-mono text-cyan-400 font-bold">{s.serviceCode} • {s.plateOrVin} ({s.fuelType})</div>
                      <div className="font-bold text-white">{s.vehicleName} — {s.serviceType}</div>
                      <div className="text-zinc-400">KH: {s.customerName} {s.batteryHealthSoH && <span className="text-emerald-400 font-bold">• SoH Pin: {s.batteryHealthSoH}%</span>} • Tổng: {formatVnd(s.totalCost)}</div>
                    </div>
                    <select
                      value={s.status}
                      onChange={(e) => apiFetch(`/api/servicecenter/appointments/${s.serviceId}/status`, { method: 'PATCH', body: JSON.stringify({ status: e.target.value }) }).then(() => { flash('Đã cập nhật lệnh dịch vụ!'); loadAll(); })}
                      className="px-2.5 py-1.5 rounded-xl bg-zinc-900 border border-white/15 text-white"
                    >
                      {['Booked', 'InService', 'QualityCheck', 'Completed', 'Cancelled'].map((st) => <option key={st} value={st}>{st}</option>)}
                    </select>
                  </div>
                ))}
              </div>

              <div className="xl:col-span-5 luxury-card rounded-3xl p-5 space-y-3">
                <h3 className="font-display font-bold text-white text-sm flex items-center gap-2"><BatteryCharging className="w-4 h-4 text-emerald-400" /> Điều phối Trạm Sạc Siêu nhanh EV</h3>
                {chargers.map((ch) => (
                  <div key={ch.stationId} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex justify-between items-center text-xs">
                    <div>
                      <div className="font-bold text-white">{ch.name}</div>
                      <div className="text-zinc-400">{ch.city} • {ch.powerKw}kW</div>
                    </div>
                    <select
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
              <h3 className="font-display font-bold text-white text-sm mb-3">Kho Phụ tùng Xe Xăng & Linh kiện Sạc/Pin EV</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                {parts.map((p) => (
                  <div key={p.partId} className={`p-3.5 rounded-2xl bg-zinc-950 border flex justify-between items-center ${p.isLowStock ? 'border-rose-500/60' : 'border-white/10'}`}>
                    <div>
                      <div className="font-bold text-white">{p.name}</div>
                      <div className="text-zinc-400">{p.category} • {formatVnd(p.unitPrice)}</div>
                    </div>
                    <div className="text-right space-y-1">
                      <div className={`font-extrabold ${p.isLowStock ? 'text-rose-400' : 'text-emerald-400'}`}>Kho: {p.stockQuantity}</div>
                      <button onClick={() => apiFetch(`/api/servicecenter/parts/${p.partId}/restock`, { method: 'PATCH', body: JSON.stringify({ addQuantity: 15 }) }).then(() => { flash('Đã nhập +15 phụ tùng!'); loadAll(); })} className="px-2 py-0.5 rounded bg-white/10 text-[10px] font-bold text-white cursor-pointer">+15 Nhập</button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* TAB 6: HR & SALES COMMISSION PAYROLL */}
        {tab === 'hr' && hrData && (
          <div className="luxury-card rounded-3xl p-5 overflow-x-auto space-y-4">
            <h3 className="font-display font-bold text-white">Bảng Lương Nhân sự, Chấm công & Hoa hồng Bán xe tự động</h3>
            <table className="w-full text-xs text-left">
              <thead className="text-zinc-400 border-b border-white/10">
                <tr><th className="py-2">Nhân sự</th><th>Phòng ban / Chức vụ</th><th>Lương cứng</th><th>Xe đã bán</th><th>Hoa hồng (%)</th><th>Tổng thực lĩnh</th><th className="text-right">Chấm công</th></tr>
              </thead>
              <tbody className="divide-y divide-white/5">
                {hrData.payroll.map((p: any) => (
                  <tr key={p.employeeId}>
                    <td className="py-2.5 font-bold text-white">{p.employeeCode} - {p.fullName}</td>
                    <td className="text-zinc-300">{p.role}<div className="text-[10px] text-zinc-500">{p.department}</div></td>
                    <td>{formatVnd(p.baseSalary)}</td>
                    <td className="font-bold text-cyan-400">{p.vehiclesSold} xe ({formatBillion(p.salesVolume)})</td>
                    <td className="font-bold text-[#E2C08D]">{formatVnd(p.commissionEarned)} ({p.commissionRate}%)</td>
                    <td className="font-extrabold text-emerald-400">{formatVnd(p.totalPay)}</td>
                    <td className="text-right space-x-1">
                      <button onClick={() => apiFetch('/api/enterprise/attendance', { method: 'POST', body: JSON.stringify({ employeeId: p.employeeId, action: 'checkin' }) }).then((r: any) => flash(r.message)).catch((e: any) => flash(e.message))} className="px-2 py-1 rounded bg-emerald-600/20 text-emerald-300 font-bold cursor-pointer">Vào ca</button>
                      <button onClick={() => apiFetch('/api/enterprise/attendance', { method: 'POST', body: JSON.stringify({ employeeId: p.employeeId, action: 'checkout' }) }).then((r: any) => flash(r.message)).catch((e: any) => flash(e.message))} className="px-2 py-1 rounded bg-indigo-600/20 text-indigo-300 font-bold cursor-pointer">Ra ca</button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* TAB 7: AI COPILOT ANALYTICS */}
        {tab === 'ai' && aiLogs && (
          <div className="luxury-card rounded-3xl p-5 space-y-4">
            <h3 className="font-display font-bold text-white flex items-center gap-2"><Bot className="w-5 h-5 text-[#E2C08D]" /> Nhật ký Hội thoại & Phân tích Nhu cầu từ AI Copilot (Web + Mobile App)</h3>
            <div className="flex flex-wrap gap-2 text-xs">
              {aiLogs.byIntent.map((x: any) => (
                <span key={x.intent} className="px-3 py-1 rounded-full bg-zinc-950 border border-[#E2C08D]/30 text-[#F3D9A4] font-mono">{x.intent}: {x.count}</span>
              ))}
            </div>
            <div className="space-y-2.5 max-h-[520px] overflow-y-auto text-xs">
              {aiLogs.recentLogs.map((l: any) => (
                <div key={l.conversationId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 space-y-1">
                  <div className="flex justify-between text-[11px] text-zinc-400">
                    <span><strong className="text-white">{l.customerName}</strong> • Kênh: <strong className="text-cyan-400">{l.channel}</strong> • Intent: <code className="text-[#E2C08D]">{l.detectedIntent}</code></span>
                    <span>{new Date(l.createdAt).toLocaleString('vi-VN')}</span>
                  </div>
                  <div className="text-white font-semibold">KH: {l.userMessage}</div>
                  <div className="text-zinc-400 line-clamp-2">AI: {l.aiResponse}</div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* TAB 8: DYNAMIC RBAC + SETTINGS (GEMINI KEY) + BACKUP */}
        {tab === 'admin' && rbac && (
          <div className="space-y-6">
            <div className="luxury-card rounded-3xl p-5 overflow-x-auto">
              <h3 className="font-display font-bold text-white mb-3">Ma trận Phân quyền Động RBAC (16 Chức năng × 6 Chức vụ)</h3>
              <table className="w-full text-xs border-collapse">
                <thead className="bg-zinc-950 text-zinc-300">
                  <tr>
                    <th className="p-2 border border-white/10 text-left">Chức năng Doanh nghiệp</th>
                    {rbac.roles.map((r: any) => <th key={r.roleId} className="p-2 border border-white/10 text-center">{r.name}</th>)}
                  </tr>
                </thead>
                <tbody>
                  {rbac.features.map((f: any) => (
                    <tr key={f.featureId}>
                      <td className="p-2 border border-white/10 font-semibold text-white">{f.nameVi} <span className="text-[10px] text-zinc-500 font-mono">({f.code})</span></td>
                      {rbac.roles.map((r: any) => {
                        const checked = rbac.permissions.some((p: any) => p.roleId === r.roleId && p.featureId === f.featureId && p.canView);
                        return (
                          <td key={r.roleId} className="p-2 border border-white/10 text-center">
                            <input type="checkbox" checked={checked} disabled={r.code === 'ADMIN' && f.code === 'ADMIN_SYSTEM'} onChange={() => toggleRbac(r.roleId, f.featureId, checked)} className="w-4 h-4 accent-[#E2C08D] cursor-pointer" />
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
              <div className="xl:col-span-8 luxury-card rounded-3xl p-5 space-y-2.5 text-xs">
                <h3 className="font-display font-bold text-white text-sm">Cấu hình Động (Giá điện/xăng TCO, Thuế trước bạ EV, Gemini AI Key)</h3>
                {settings.map((s) => (
                  <div key={s.settingKey} className="p-3 rounded-xl bg-zinc-950 border border-white/10 flex flex-wrap justify-between items-center gap-2">
                    <div>
                      <div className="font-mono font-bold text-[#E2C08D]">{s.settingKey}</div>
                      <div className="text-[11px] text-zinc-400">{s.description}</div>
                    </div>
                    <input
                      defaultValue={s.settingValue}
                      onBlur={(e) => {
                        if (e.target.value !== s.settingValue) {
                          apiFetch('/api/enterprise/settings', { method: 'PUT', body: JSON.stringify({ settingKey: s.settingKey, settingValue: e.target.value }) })
                            .then(() => { flash(`Đã cập nhật ${s.settingKey}`); loadAll(); });
                        }
                      }}
                      className="w-48 px-2.5 py-1.5 rounded-lg bg-zinc-900 border border-white/15 text-white text-right font-mono"
                    />
                  </div>
                ))}
              </div>

              <div className="xl:col-span-4 luxury-card rounded-3xl p-5 space-y-4">
                <h3 className="font-display font-bold text-white text-sm flex items-center gap-2"><Database className="w-4 h-4 text-emerald-400" /> Sao lưu Toàn hệ thống</h3>
                <p className="text-xs text-zinc-400">Xuất bản chụp dữ liệu 24 bảng AutoVerseDB ra tệp JSON để lưu trữ an toàn.</p>
                <button onClick={() => downloadAuthFile('/api/enterprise/backup/export', 'AutoVerseDB_Backup.json')} className="w-full py-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold cursor-pointer">
                  Tải Backup JSON ngay
                </button>

                <div className="pt-4 border-t border-white/10 space-y-2 text-xs">
                  <div className="font-bold text-white">Quản lý Khuyến mãi & Voucher ({promos.length})</div>
                  <div className="flex gap-1.5">
                    <input value={newPromoCode} onChange={(e) => setNewPromoCode(e.target.value.toUpperCase())} placeholder="MÃ (VD: TET2027)" className="w-28 px-2 py-1.5 rounded-lg bg-zinc-950 border border-white/10 text-white font-mono" />
                    <input value={newPromoTitle} onChange={(e) => setNewPromoTitle(e.target.value)} placeholder="Tên ưu đãi" className="flex-1 px-2 py-1.5 rounded-lg bg-zinc-950 border border-white/10 text-white" />
                  </div>
                  <div className="flex gap-1.5">
                    <input type="number" value={newPromoAmount} onChange={(e) => setNewPromoAmount(e.target.value)} className="flex-1 px-2 py-1.5 rounded-lg bg-zinc-950 border border-white/10 text-white" />
                    <button
                      onClick={async () => {
                        if (!newPromoCode || !newPromoTitle) return;
                        await apiFetch('/api/enterprise/promotions', {
                          method: 'POST',
                          body: JSON.stringify({ code: newPromoCode, title: newPromoTitle, description: 'Chương trình ưu đãi từ ERP', applicableFuelType: 'All', discountAmount: Number(newPromoAmount), discountPercent: 0, startDate: new Date().toISOString(), endDate: new Date(Date.now() + 30 * 86400000).toISOString() }),
                        });
                        setNewPromoCode(''); setNewPromoTitle(''); flash('Đã phát hành mã khuyến mãi mới!'); loadAll();
                      }}
                      className="px-3 py-1.5 rounded-lg gold-gradient text-zinc-950 font-bold cursor-pointer"
                    >
                      + Tạo
                    </button>
                  </div>
                  <div className="space-y-1 max-h-36 overflow-y-auto">
                    {promos.map((p) => (
                      <div key={p.promotionId} className="p-2 rounded-lg bg-zinc-950 border border-white/10 flex justify-between items-center">
                        <span><code className="text-[#E2C08D] font-bold">{p.code}</code> — {p.title}</span>
                        <button onClick={() => apiFetch(`/api/enterprise/promotions/${p.promotionId}/toggle`, { method: 'PATCH' }).then(loadAll)} className={`px-2 py-0.5 rounded text-[10px] font-bold cursor-pointer ${p.isActive ? 'bg-emerald-500/20 text-emerald-300' : 'bg-zinc-800 text-zinc-500'}`}>
                          {p.isActive ? 'Bật' : 'Tắt'}
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* MODAL IN HỢP ĐỒNG MUA BÁN XE CHUẨN A4 */}
        {contractOrder && (
          <div className="fixed inset-0 z-50 bg-black/85 flex items-center justify-center p-4 overflow-y-auto">
            <div className="bg-white text-zinc-900 rounded-2xl max-w-2xl w-full p-8 space-y-5 shadow-2xl">
              <div className="text-center border-b border-zinc-300 pb-4">
                <div className="text-xs font-bold uppercase tracking-widest">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div>
                <div className="text-xs font-semibold">Độc lập – Tự do – Hạnh phúc</div>
                <h2 className="font-display text-xl font-extrabold mt-3">HỢP ĐỒNG ĐẶT CỌC &amp; MUA BÁN XE Ô TÔ</h2>
                <div className="text-xs text-zinc-600">Số hợp đồng: <strong>{contractOrder.orderCode}</strong> • Ngày lập: {new Date(contractOrder.createdAt).toLocaleDateString('vi-VN')}</div>
              </div>
              <div className="grid grid-cols-2 gap-4 text-xs">
                <div className="p-3 bg-zinc-50 rounded-xl border border-zinc-200">
                  <div className="font-bold uppercase text-zinc-500">Bên Bán (AutoVerse)</div>
                  <div className="font-bold mt-1">CÔNG TY CP TẬP ĐOÀN AUTOVERSE ENTERPRISE</div>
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
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50 w-44">Dòng xe / Nhiên liệu</td><td className="p-2 font-bold">{contractOrder.modelName} ({contractOrder.fuelType})</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Số khung (VIN)</td><td className="p-2 font-mono font-bold">{contractOrder.vinNumber} • Màu: {contractOrder.exteriorColor}</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Giá xe &amp; Tùy chọn</td><td className="p-2">{formatVnd(contractOrder.vehicleBasePrice + contractOrder.optionsPrice)}</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Ưu đãi / Thuế trước bạ</td><td className="p-2">Giảm: -{formatVnd(contractOrder.discountAmount)} | Trước bạ: {formatVnd(contractOrder.registrationTax)}</td></tr>
                  <tr className="border-b border-zinc-200"><td className="p-2 font-semibold bg-zinc-50">Tổng giá lăn bánh</td><td className="p-2 font-extrabold text-sm">{formatVnd(contractOrder.totalOnRoadPrice)}</td></tr>
                  <tr><td className="p-2 font-semibold bg-zinc-50">Tiền đặt cọc / Phương thức</td><td className="p-2 font-bold">{formatVnd(contractOrder.depositAmount)} ({contractOrder.paymentType === 'Installment' ? `Trả góp ${contractOrder.loanTermMonths} tháng` : 'Trả thẳng 100%'})</td></tr>
                </tbody>
              </table>
              <div className="grid grid-cols-2 text-center text-xs pt-6 pb-4">
                <div><strong>ĐẠI DIỆN BÊN BÁN</strong><div className="text-zinc-400 mt-10">(Ký, đóng dấu điện tử)</div></div>
                <div><strong>ĐẠI DIỆN BÊN MUA</strong><div className="text-zinc-400 mt-10">({contractOrder.customerName})</div></div>
              </div>
              <div className="flex justify-end gap-2 no-print pt-2 border-t border-zinc-200">
                <button onClick={() => setContractOrder(null)} className="px-4 py-2 rounded-xl bg-zinc-200 text-zinc-800 text-xs font-bold cursor-pointer">Đóng</button>
                <button onClick={() => window.print()} className="px-4 py-2 rounded-xl bg-zinc-900 text-white text-xs font-bold cursor-pointer">In Hợp đồng A4 / Lưu PDF</button>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
};
