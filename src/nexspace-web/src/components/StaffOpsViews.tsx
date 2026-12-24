import React, { useEffect, useState, useCallback } from 'react';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, PieChart, Pie, Cell,
} from 'recharts';
import {
  TrendingUp, Users, Wrench, AlertTriangle, QrCode, CheckCircle2, LogOut, Coffee, Plus, ShoppingCart, Trash2, Clock,
} from 'lucide-react';
import { apiFetch } from '../api';
import { dict, formatVnd, type Lang } from '../i18n';

// ===================== 1. EXECUTIVE DASHBOARD =====================
export const DashboardView: React.FC<{ lang: Lang; refreshTrigger: number }> = ({ lang, refreshTrigger }) => {
  const t = dict[lang];
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    apiFetch('/api/dashboard/summary').then(setData).catch(console.error);
  }, [refreshTrigger]);

  if (!data) return <div className="p-8 text-slate-400 text-sm">Đang tải dữ liệu tổng quan...</div>;
  const { kpis, revenueChart, spaceTypeChart, lowStockItems, liveBookings } = data;

  return (
    <div className="space-y-6">
      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
        <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>{t.totalRevenue}</span>
            <TrendingUp className="w-4 h-4 text-emerald-400" />
          </div>
          <div className="text-2xl font-extrabold text-white mt-2">{formatVnd(kpis.totalRevenue)}</div>
          <div className="text-[11px] text-slate-400 mt-1">
            Phòng: {formatVnd(kpis.bookingRevenue)} • Pantry: {formatVnd(kpis.pantryRevenue)}
          </div>
        </div>

        <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>{t.occupancy}</span>
            <Clock className="w-4 h-4 text-cyan-400" />
          </div>
          <div className="text-2xl font-extrabold text-cyan-400 mt-2">{kpis.occupancyRate}%</div>
          <div className="text-[11px] text-slate-400 mt-1">
            Đang sử dụng: {kpis.activeCheckedIn}/{kpis.totalSpaces} • Bảo trì: {kpis.maintenanceSpaces}
          </div>
        </div>

        <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>{t.activeMembers}</span>
            <Users className="w-4 h-4 text-indigo-400" />
          </div>
          <div className="text-2xl font-extrabold text-white mt-2">{kpis.totalMembers}</div>
          <div className="text-[11px] text-emerald-400 mt-1">Tích điểm & nâng hạng tự động</div>
        </div>

        <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-5">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>{t.openTickets}</span>
            <Wrench className="w-4 h-4 text-amber-400" />
          </div>
          <div className="text-2xl font-extrabold text-amber-400 mt-2">{kpis.openTickets}</div>
          <div className="text-[11px] text-rose-400 mt-1">
            Cảnh báo kho Pantry sắp hết: {kpis.lowStockCount} món
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <div className="xl:col-span-8 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-4">Doanh thu 7 ngày gần nhất (Booking & Pantry POS)</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={revenueChart}>
                <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                <XAxis dataKey="date" stroke="#94a3b8" fontSize={11} />
                <YAxis stroke="#94a3b8" fontSize={11} tickFormatter={(v) => `${Math.round(v / 1000)}k`} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #334155', borderRadius: 12, fontSize: 12 }}
                  formatter={(v: any) => formatVnd(Number(v))}
                />
                <Bar dataKey="bookingRevenue" name="Đặt chỗ & Sự kiện" fill="#6366f1" radius={[6, 6, 0, 0]} />
                <Bar dataKey="pantryRevenue" name="Quầy POS Pantry" fill="#06b6d4" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="xl:col-span-4 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-4">Cơ cấu Doanh thu theo Loại Không gian</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={spaceTypeChart} dataKey="revenue" nameKey="name" innerRadius={50} outerRadius={85} paddingAngle={3}>
                  {spaceTypeChart.map((entry: any, idx: number) => (
                    <Cell key={idx} fill={entry.color || '#6366f1'} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #334155', borderRadius: 12, fontSize: 12 }} formatter={(v: any) => formatVnd(Number(v))} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Live Bookings & Low Stock Alerts */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <div className="xl:col-span-8 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3">Lịch đang hoạt động & sắp tới</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-xs text-left">
              <thead className="text-slate-400 border-b border-slate-800">
                <tr>
                  <th className="py-2">Mã đơn / QR</th>
                  <th>Khách hàng</th>
                  <th>Không gian</th>
                  <th>Trạng thái</th>
                  <th className="text-right">Tổng tiền</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/70">
                {liveBookings.map((b: any) => (
                  <tr key={b.bookingId}>
                    <td className="py-2.5 font-mono text-cyan-400">{b.bookingCode}<div className="text-[10px] text-slate-500">{b.qrToken}</div></td>
                    <td className="text-white font-medium">{b.memberName}</td>
                    <td className="text-slate-300">{b.spaceCode} - {b.spaceName}</td>
                    <td>
                      <span className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${
                        b.status === 'CheckedIn' ? 'bg-rose-500/20 text-rose-300' : 'bg-amber-500/20 text-amber-300'
                      }`}>{b.status}</span>
                    </td>
                    <td className="text-right text-emerald-400 font-bold">{formatVnd(b.totalAmount)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="xl:col-span-4 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-rose-300 flex items-center gap-2 mb-3">
            <AlertTriangle className="w-4 h-4" /> Cảnh báo Tồn kho Pantry thấp
          </h3>
          {lowStockItems.length === 0 ? (
            <p className="text-xs text-slate-400">Tất cả mặt hàng Pantry đều đủ tồn kho.</p>
          ) : (
            <div className="space-y-2.5">
              {lowStockItems.map((it: any) => (
                <div key={it.itemId} className="p-3 rounded-xl bg-rose-500/10 border border-rose-500/30 flex items-center justify-between text-xs">
                  <div className="flex items-center gap-2">
                    <span className="text-lg">{it.imageEmoji}</span>
                    <div>
                      <div className="font-bold text-white">{it.name}</div>
                      <div className="text-[10px] text-rose-300">Ngưỡng tối thiểu: {it.lowStockThreshold}</div>
                    </div>
                  </div>
                  <span className="px-2.5 py-1 rounded-lg bg-rose-600 text-white font-bold">Còn {it.stockQuantity}</span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

// ===================== 2. QR CHECK-IN / CHECK-OUT & OVERTIME =====================
export const QrCheckInView: React.FC<{ refreshTrigger: number }> = ({ refreshTrigger }) => {
  const [qrInput, setQrInput] = useState('');
  const [simulateOvertime, setSimulateOvertime] = useState(false);
  const [bookings, setBookings] = useState<any[]>([]);
  const [result, setResult] = useState<{ ok: boolean; msg: string; detail?: any } | null>(null);

  const loadBookings = useCallback(() => {
    apiFetch('/api/bookings').then(setBookings).catch(console.error);
  }, []);

  useEffect(() => { loadBookings(); }, [loadBookings, refreshTrigger]);

  const handleScan = async (action: 'checkin' | 'checkout', tokenOverride?: string) => {
    const token = (tokenOverride ?? qrInput).trim();
    if (!token) return;
    setResult(null);
    try {
      const endpoint = action === 'checkin' ? '/api/bookings/qr-checkin' : '/api/bookings/qr-checkout';
      const res = await apiFetch(endpoint, {
        method: 'POST',
        body: JSON.stringify({ qrToken: token, simulatedExtraMinutes: action === 'checkout' && simulateOvertime ? 45 : null }),
      });
      setResult({ ok: true, msg: res.message, detail: res });
      setQrInput('');
      loadBookings();
    } catch (err: any) {
      setResult({ ok: false, msg: err.message });
    }
  };

  return (
    <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
      <div className="xl:col-span-5 bg-slate-900/80 border border-slate-800 rounded-3xl p-6 space-y-4">
        <div className="flex items-center gap-2 text-cyan-400 font-bold text-sm">
          <QrCode className="w-5 h-5" /> Trạm Quét QR Pass & Tự động tính Overtime
        </div>
        <input
          value={qrInput}
          onChange={(e) => setQrInput(e.target.value.toUpperCase())}
          placeholder="Nhập/Quét mã QR (VD: NEX-QR-NEXT01 hoặc BK-2026-0005)"
          className="w-full px-4 py-3 rounded-xl bg-slate-950 border border-slate-700 text-sm font-mono text-white focus:border-cyan-500 focus:outline-none"
        />

        <label className="flex items-center gap-2 text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-xl p-3 cursor-pointer">
          <input type="checkbox" checked={simulateOvertime} onChange={(e) => setSimulateOvertime(e.target.checked)} className="accent-amber-500" />
          <span><strong>Chế độ Demo Overtime:</strong> Giả lập khách Check-out trễ +45 phút để kiểm thử tự động tính phụ phí (×1.5)</span>
        </label>

        <div className="grid grid-cols-2 gap-3">
          <button onClick={() => handleScan('checkin')} className="py-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer">
            <CheckCircle2 className="w-4 h-4" /> Xác nhận Check-in
          </button>
          <button onClick={() => handleScan('checkout')} className="py-3 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer">
            <LogOut className="w-4 h-4" /> Xác nhận Check-out
          </button>
        </div>

        {result && (
          <div className={`p-4 rounded-2xl border text-xs space-y-1 ${result.ok ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200' : 'bg-rose-500/15 border-rose-500/40 text-rose-200'}`}>
            <div className="font-bold">{result.msg}</div>
            {result.detail?.overtimeFee > 0 && (
              <div>Phụ phí quá giờ ({result.detail.overtimeMinutes}p): <strong className="text-amber-300">{formatVnd(result.detail.overtimeFee)}</strong> • Tổng cuối: <strong className="text-white">{formatVnd(result.detail.totalAmount)}</strong></div>
            )}
          </div>
        )}
      </div>

      <div className="xl:col-span-7 bg-slate-900/80 border border-slate-800 rounded-3xl p-6">
        <h3 className="text-sm font-bold text-white mb-3">Danh sách Đơn Đặt chỗ (Bấm nhanh để Check-in / Check-out)</h3>
        <div className="space-y-2.5 max-h-[520px] overflow-y-auto pr-1">
          {bookings.map((b) => (
            <div key={b.bookingId} className="p-3.5 rounded-2xl bg-slate-950 border border-slate-800 flex flex-wrap items-center justify-between gap-3 text-xs">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-mono font-bold text-cyan-400">{b.qrToken}</span>
                  <span className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${
                    b.status === 'CheckedIn' ? 'bg-rose-500/20 text-rose-300' :
                    b.status === 'Confirmed' ? 'bg-amber-500/20 text-amber-300' :
                    b.status === 'Completed' ? 'bg-emerald-500/20 text-emerald-300' : 'bg-slate-700 text-slate-300'
                  }`}>{b.status}</span>
                </div>
                <div className="text-white font-semibold mt-0.5">{b.member.fullName} — {b.space.spaceCode} ({b.space.name})</div>
                <div className="text-slate-400">
                  {new Date(b.startTime).toLocaleString('vi-VN')} → {new Date(b.endTime).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })}
                  {b.overtimeFee > 0 && <span className="text-amber-400 ml-2">• Overtime: {formatVnd(b.overtimeFee)}</span>}
                </div>
              </div>
              <div className="flex items-center gap-2">
                {b.status === 'Confirmed' && (
                  <button onClick={() => handleScan('checkin', b.qrToken)} className="px-3 py-1.5 rounded-lg bg-emerald-600/25 border border-emerald-500/40 text-emerald-300 font-bold hover:bg-emerald-600 hover:text-white cursor-pointer">
                    Check-in
                  </button>
                )}
                {b.status === 'CheckedIn' && (
                  <button onClick={() => handleScan('checkout', b.qrToken)} className="px-3 py-1.5 rounded-lg bg-indigo-600/25 border border-indigo-500/40 text-indigo-300 font-bold hover:bg-indigo-600 hover:text-white cursor-pointer">
                    Check-out
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

// ===================== 3. EQUIPMENT & MAINTENANCE TICKETS =====================
export const EquipmentMaintenanceView: React.FC = () => {
  const [equipment, setEquipment] = useState<any[]>([]);
  const [tickets, setTickets] = useState<any[]>([]);
  const [spaces, setSpaces] = useState<any[]>([]);
  const [title, setTitle] = useState('');
  const [spaceId, setSpaceId] = useState('');
  const [priority, setPriority] = useState('High');
  const [cost, setCost] = useState('300000');

  const loadAll = useCallback(async () => {
    const [eq, tk, sp] = await Promise.all([
      apiFetch('/api/equipment'),
      apiFetch('/api/equipment/tickets'),
      apiFetch('/api/spaces'),
    ]);
    setEquipment(eq);
    setTickets(tk);
    setSpaces(sp);
  }, []);

  useEffect(() => { loadAll(); }, [loadAll]);

  const handleCreateTicket = async (e: React.FormEvent) => {
    e.preventDefault();
    await apiFetch('/api/equipment/tickets', {
      method: 'POST',
      body: JSON.stringify({
        spaceId: spaceId ? Number(spaceId) : null,
        equipmentId: null,
        title,
        description: 'Báo cáo sự cố trực tiếp từ hệ thống quản trị',
        priority,
        estimatedCost: Number(cost) || 0,
      }),
    });
    setTitle('');
    loadAll();
  };

  const updateTicketStatus = async (id: number, status: string) => {
    await apiFetch(`/api/equipment/tickets/${id}`, {
      method: 'PATCH',
      body: JSON.stringify({ status }),
    });
    loadAll();
  };

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <form onSubmit={handleCreateTicket} className="xl:col-span-4 bg-slate-900/80 border border-slate-800 rounded-3xl p-5 space-y-3">
          <h3 className="text-sm font-bold text-white flex items-center gap-2"><Wrench className="w-4 h-4 text-amber-400" /> Lập Phiếu Bảo trì / Khóa sự cố</h3>
          <p className="text-[11px] text-slate-400">Phiếu mức <strong>High / Critical</strong> sẽ tự động khóa không gian trên Bản đồ 2D cho đến khi xử lý xong (Resolved).</p>
          <input required value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Mô tả sự cố (VD: Đèn phòng Orion nhấp nháy)" className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white" />
          <select value={spaceId} onChange={(e) => setSpaceId(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white">
            <option value="">-- Chọn không gian bị sự cố --</option>
            {spaces.map((s) => <option key={s.spaceId} value={s.spaceId}>{s.spaceCode} - {s.name} ({s.status})</option>)}
          </select>
          <div className="grid grid-cols-2 gap-2">
            <select value={priority} onChange={(e) => setPriority(e.target.value)} className="px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white">
              <option value="Low">Mức Low</option>
              <option value="Medium">Mức Medium</option>
              <option value="High">Mức High (Khóa 2D)</option>
              <option value="Critical">Mức Critical (Khóa 2D)</option>
            </select>
            <input type="number" value={cost} onChange={(e) => setCost(e.target.value)} placeholder="Chi phí dự kiến" className="px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white" />
          </div>
          <button type="submit" className="w-full py-2.5 rounded-xl bg-amber-600 hover:bg-amber-500 text-white text-xs font-bold cursor-pointer">
            Tạo Phiếu Bảo trì
          </button>
        </form>

        <div className="xl:col-span-8 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3">Danh sách Phiếu Bảo trì & Đồng bộ trạng thái 2D</h3>
          <div className="space-y-2.5">
            {tickets.map((tk) => (
              <div key={tk.ticketId} className="p-3.5 rounded-2xl bg-slate-950 border border-slate-800 flex flex-wrap items-center justify-between gap-3 text-xs">
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-mono text-amber-400 font-bold">{tk.ticketCode}</span>
                    <span className="px-2 py-0.5 rounded-full bg-slate-800 text-slate-200 font-semibold">{tk.priority}</span>
                    <span className={`px-2 py-0.5 rounded-full font-bold ${tk.status === 'Resolved' ? 'bg-emerald-500/20 text-emerald-300' : 'bg-rose-500/20 text-rose-300'}`}>{tk.status}</span>
                  </div>
                  <div className="text-white font-bold mt-1">{tk.title}</div>
                  <div className="text-slate-400">Đối tượng: {tk.spaceName || tk.equipmentName || 'Chung'} • Dự toán: {formatVnd(tk.estimatedCost)}</div>
                </div>
                <div className="flex gap-1.5">
                  {tk.status === 'Open' && (
                    <button onClick={() => updateTicketStatus(tk.ticketId, 'InProgress')} className="px-2.5 py-1.5 rounded-lg bg-indigo-600 text-white font-semibold cursor-pointer">Nhận xử lý</button>
                  )}
                  {tk.status !== 'Resolved' && (
                    <button onClick={() => updateTicketStatus(tk.ticketId, 'Resolved')} className="px-2.5 py-1.5 rounded-lg bg-emerald-600 text-white font-semibold cursor-pointer">Hoàn tất & Mở khóa 2D</button>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Equipment Inventory */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
        <h3 className="text-sm font-bold text-white mb-3">Kho Thiết bị Sự kiện Cho thuê</h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {equipment.map((eq) => (
            <div key={eq.equipmentId} className="p-4 rounded-2xl bg-slate-950 border border-slate-800 text-xs flex justify-between items-center">
              <div>
                <div className="text-cyan-400 font-mono font-bold">{eq.equipmentCode} • {eq.category}</div>
                <div className="text-white font-bold text-sm mt-0.5">{eq.name}</div>
                <div className="text-emerald-400 mt-1">{formatVnd(eq.hourlyRentalRate)}/giờ</div>
              </div>
              <div className="text-right">
                <div className="text-lg font-extrabold text-white">{eq.availableQuantity}/{eq.totalQuantity}</div>
                <div className="text-[10px] text-slate-400">{eq.conditionStatus}</div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

// ===================== 4. PANTRY POS & INVENTORY =====================
export const PantryPosView: React.FC = () => {
  const [items, setItems] = useState<any[]>([]);
  const [members, setMembers] = useState<any[]>([]);
  const [orders, setOrders] = useState<any[]>([]);
  const [cart, setCart] = useState<Record<number, number>>({});
  const [memberId, setMemberId] = useState<string>('');
  const [msg, setMsg] = useState('');

  const loadAll = useCallback(async () => {
    const [its, mbs, ords] = await Promise.all([
      apiFetch('/api/pantry/items'),
      apiFetch('/api/members'),
      apiFetch('/api/pantry/orders'),
    ]);
    setItems(its);
    setMembers(mbs);
    setOrders(ords);
  }, []);

  useEffect(() => { loadAll(); }, [loadAll]);

  const addToCart = (itemId: number) => setCart((prev) => ({ ...prev, [itemId]: (prev[itemId] || 0) + 1 }));
  const removeFromCart = (itemId: number) => {
    setCart((prev) => {
      const next = { ...prev };
      delete next[itemId];
      return next;
    });
  };

  const cartLines = Object.entries(cart)
    .map(([id, qty]) => {
      const item = items.find((x) => x.itemId === Number(id));
      return item ? { ...item, qty, lineTotal: item.unitPrice * qty } : null;
    })
    .filter(Boolean) as any[];

  const subTotal = cartLines.reduce((acc, x) => acc + x.lineTotal, 0);
  const selectedMember = members.find((m) => String(m.memberId) === memberId);
  const discount = selectedMember ? Math.round((subTotal * selectedMember.tier.discountPercent) / 100) : 0;
  const finalTotal = Math.max(0, subTotal - discount);

  const handleCheckout = async () => {
    if (cartLines.length === 0) return;
    setMsg('');
    try {
      const res = await apiFetch('/api/pantry/checkout', {
        method: 'POST',
        body: JSON.stringify({
          memberId: memberId ? Number(memberId) : null,
          paymentMethod: 'QR_Transfer',
          items: cartLines.map((l) => ({ itemId: l.itemId, quantity: l.qty })),
        }),
      });
      setMsg(res.message);
      setCart({});
      loadAll();
    } catch (err: any) {
      setMsg(err.message);
    }
  };

  const handleRestock = async (itemId: number) => {
    await apiFetch(`/api/pantry/items/${itemId}/restock`, {
      method: 'PATCH',
      body: JSON.stringify({ addQuantity: 20 }),
    });
    loadAll();
  };

  return (
    <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
      <div className="xl:col-span-8 space-y-4">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {items.map((it) => (
            <div key={it.itemId} className={`p-4 rounded-2xl bg-slate-900/80 border flex flex-col justify-between gap-2 ${it.isLowStock ? 'border-rose-500/60' : 'border-slate-800'}`}>
              <div className="flex items-start justify-between">
                <span className="text-3xl">{it.imageEmoji}</span>
                <span className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${it.isLowStock ? 'bg-rose-500/20 text-rose-300' : 'bg-slate-800 text-slate-300'}`}>
                  Kho: {it.stockQuantity}
                </span>
              </div>
              <div>
                <div className="text-sm font-bold text-white">{it.name}</div>
                <div className="text-xs text-emerald-400 font-bold mt-0.5">{formatVnd(it.unitPrice)}</div>
              </div>
              <div className="flex gap-2 pt-1">
                <button onClick={() => addToCart(it.itemId)} disabled={it.stockQuantity <= 0} className="flex-1 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold flex items-center justify-center gap-1 cursor-pointer disabled:opacity-40">
                  <Plus className="w-3.5 h-3.5" /> Thêm POS
                </button>
                {it.isLowStock && (
                  <button onClick={() => handleRestock(it.itemId)} className="px-2.5 py-1.5 rounded-xl bg-emerald-600/20 border border-emerald-500/40 text-emerald-300 text-[11px] font-bold cursor-pointer">
                    +20 Kho
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>

        {/* Recent POS Orders */}
        <div className="bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3 flex items-center gap-2"><Coffee className="w-4 h-4 text-cyan-400" /> Lịch sử Hóa đơn POS Pantry</h3>
          <div className="space-y-2 max-h-56 overflow-y-auto text-xs">
            {orders.map((o) => (
              <div key={o.orderId} className="p-2.5 rounded-xl bg-slate-950 border border-slate-800 flex justify-between items-center">
                <div>
                  <span className="font-mono font-bold text-cyan-400">{o.orderCode}</span> • <strong className="text-white">{o.memberName}</strong>
                  <div className="text-[11px] text-slate-400">{o.items.map((x: any) => `${x.name} x${x.quantity}`).join(', ')}</div>
                </div>
                <div className="text-right">
                  <div className="text-emerald-400 font-bold">{formatVnd(o.totalAmount)}</div>
                  <div className="text-[10px] text-slate-500">{new Date(o.orderDate).toLocaleString('vi-VN')}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* POS Cart */}
      <div className="xl:col-span-4 bg-slate-900/80 border border-slate-800 rounded-3xl p-5 flex flex-col justify-between h-fit space-y-4">
        <div className="space-y-3">
          <h3 className="text-sm font-bold text-white flex items-center gap-2"><ShoppingCart className="w-4 h-4 text-emerald-400" /> Hóa đơn Thanh toán POS</h3>
          <select value={memberId} onChange={(e) => setMemberId(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white">
            <option value="">Khách vãng lai (0% giảm giá)</option>
            {members.map((m) => (
              <option key={m.memberId} value={m.memberId}>{m.memberCode} - {m.fullName} (Giảm {m.tier.discountPercent}%)</option>
            ))}
          </select>

          <div className="space-y-2 max-h-64 overflow-y-auto">
            {cartLines.length === 0 ? (
              <p className="text-xs text-slate-500 text-center py-6">Chưa chọn món nào.</p>
            ) : (
              cartLines.map((l) => (
                <div key={l.itemId} className="p-2.5 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between text-xs">
                  <div>
                    <div className="font-bold text-white">{l.name}</div>
                    <div className="text-slate-400">{formatVnd(l.unitPrice)} × {l.qty}</div>
                  </div>
                  <div className="flex items-center gap-2">
                    <span className="font-bold text-emerald-400">{formatVnd(l.lineTotal)}</span>
                    <button onClick={() => removeFromCart(l.itemId)} className="text-rose-400 cursor-pointer"><Trash2 className="w-3.5 h-3.5" /></button>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>

        <div className="border-t border-slate-800 pt-3 space-y-1.5 text-xs">
          <div className="flex justify-between text-slate-400"><span>Tạm tính:</span><span>{formatVnd(subTotal)}</span></div>
          {discount > 0 && <div className="flex justify-between text-emerald-400"><span>Chiết khấu VIP:</span><span>-{formatVnd(discount)}</span></div>}
          <div className="flex justify-between text-base font-extrabold text-white pt-1"><span>Tổng cộng:</span><span className="text-emerald-400">{formatVnd(finalTotal)}</span></div>
          {msg && <div className="p-2 rounded-lg bg-emerald-500/15 text-emerald-300 text-xs">{msg}</div>}
          <button onClick={handleCheckout} disabled={cartLines.length === 0} className="w-full py-3 mt-2 rounded-xl bg-gradient-to-r from-emerald-600 to-cyan-600 text-white font-bold text-xs cursor-pointer disabled:opacity-40">
            Thanh toán & Trừ kho tự động
          </button>
        </div>
      </div>
    </div>
  );
};
