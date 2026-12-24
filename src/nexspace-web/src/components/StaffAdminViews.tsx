import React, { useEffect, useState, useCallback } from 'react';
import {
  Award, Coins, Download, Printer, Shield, Database, Upload, UserCheck, Clock, Plus, CheckCircle2,
} from 'lucide-react';
import { apiFetch, downloadFile } from '../api';
import { dict, formatVnd, type Lang } from '../i18n';

// ===================== 5. MEMBERS & PROMOTIONS =====================
export const MembersPromosView: React.FC = () => {
  const [members, setMembers] = useState<any[]>([]);
  const [promos, setPromos] = useState<any[]>([]);
  const [search, setSearch] = useState('');
  const [pCode, setPCode] = useState('');
  const [pTitle, setPTitle] = useState('');
  const [pDiscount, setPDiscount] = useState('10');

  const loadAll = useCallback(async () => {
    const [m, p] = await Promise.all([
      apiFetch(`/api/members?q=${encodeURIComponent(search)}`),
      apiFetch('/api/members/promotions'),
    ]);
    setMembers(m);
    setPromos(p);
  }, [search]);

  useEffect(() => { loadAll(); }, [loadAll]);

  const handleTopUp = async (id: number) => {
    await apiFetch(`/api/members/${id}/topup`, {
      method: 'POST',
      body: JSON.stringify({ addCredits: 5, addPoints: 200 }),
    });
    loadAll();
  };

  const handleCreatePromo = async (e: React.FormEvent) => {
    e.preventDefault();
    const now = new Date();
    const end = new Date();
    end.setDate(end.getDate() + 30);
    await apiFetch('/api/members/promotions', {
      method: 'POST',
      body: JSON.stringify({
        code: pCode,
        title: pTitle,
        description: 'Ưu đãi đặc biệt từ NexSpace Hub',
        discountPercent: Number(pDiscount),
        minTierId: 1,
        startDate: now.toISOString(),
        endDate: end.toISOString(),
        usageLimit: 100,
      }),
    });
    setPCode('');
    setPTitle('');
    loadAll();
  };

  return (
    <div className="space-y-6">
      <div className="bg-slate-900/80 border border-slate-800 rounded-3xl p-5 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="text-sm font-bold text-white flex items-center gap-2"><Award className="w-4 h-4 text-amber-400" /> Quản lý Thành viên, Hạng VIP & Ví Credit</h3>
          <input value={search} onChange={(e) => setSearch(e.target.value)} placeholder="Tìm tên, mã KH, SĐT..." className="px-3 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white w-60" />
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead className="text-slate-400 border-b border-slate-800">
              <tr>
                <th className="py-2">Mã KH</th>
                <th>Họ tên / Công ty</th>
                <th>Hạng Thành viên</th>
                <th>Điểm tích lũy</th>
                <th>Ví Credit</th>
                <th className="text-right">Thao tác</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {members.map((m) => (
                <tr key={m.memberId}>
                  <td className="py-2.5 font-mono text-cyan-400">{m.memberCode}</td>
                  <td><div className="font-bold text-white">{m.fullName}</div><div className="text-[10px] text-slate-400">{m.companyName || m.email}</div></td>
                  <td><span className="px-2.5 py-0.5 rounded-full font-bold text-white text-[10px]" style={{ backgroundColor: m.tier.badgeColor }}>{m.tier.name} (-{m.tier.discountPercent}%)</span></td>
                  <td className="font-bold text-amber-400">{m.points.toLocaleString()} pts</td>
                  <td className="font-bold text-cyan-400">{m.creditHoursBalance} giờ</td>
                  <td className="text-right">
                    <button onClick={() => handleTopUp(m.memberId)} className="px-2.5 py-1 rounded-lg bg-cyan-600/20 border border-cyan-500/40 text-cyan-300 font-bold hover:bg-cyan-600 hover:text-white cursor-pointer">
                      <Coins className="w-3 h-3 inline mr-1" /> +5h Credit & +200đ
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Promotions */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <form onSubmit={handleCreatePromo} className="xl:col-span-4 bg-slate-900/80 border border-slate-800 rounded-3xl p-5 space-y-3">
          <h3 className="text-sm font-bold text-white flex items-center gap-1.5"><Plus className="w-4 h-4 text-emerald-400" /> Tạo Voucher Khuyến mãi mới</h3>
          <input required value={pCode} onChange={(e) => setPCode(e.target.value.toUpperCase())} placeholder="Mã Voucher (VD: SUMMER20)" className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white uppercase" />
          <input required value={pTitle} onChange={(e) => setPTitle(e.target.value)} placeholder="Tên chương trình khuyến mãi" className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white" />
          <input type="number" min={1} max={50} value={pDiscount} onChange={(e) => setPDiscount(e.target.value)} placeholder="% Giảm giá" className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white" />
          <button type="submit" className="w-full py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">Phát hành Voucher</button>
        </form>

        <div className="xl:col-span-8 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3">Danh sách Chương trình Khuyến mãi</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {promos.map((p) => (
              <div key={p.promotionId} className="p-3.5 rounded-2xl bg-slate-950 border border-slate-800 flex justify-between items-center text-xs">
                <div>
                  <div className="flex items-center gap-2">
                    <code className="px-2 py-0.5 rounded bg-indigo-500/20 text-indigo-300 font-bold">{p.code}</code>
                    <span className="text-emerald-400 font-bold">-{p.discountPercent}%</span>
                  </div>
                  <div className="text-white font-bold mt-1">{p.title}</div>
                  <div className="text-[10px] text-slate-400">Đã dùng: {p.usedCount}/{p.usageLimit} • Hạng: {p.minTierName}</div>
                </div>
                <button
                  onClick={() => apiFetch(`/api/members/promotions/${p.promotionId}/toggle`, { method: 'PATCH' }).then(loadAll)}
                  className={`px-2.5 py-1 rounded-lg font-bold cursor-pointer ${p.isActive ? 'bg-emerald-500/20 text-emerald-300' : 'bg-slate-800 text-slate-400'}`}
                >
                  {p.isActive ? 'Đang bật' : 'Đã tắt'}
                </button>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

// ===================== 6. HR, ATTENDANCE & PAYROLL (Khắc phục hạn chế báo cáo mẫu!) =====================
export const HrPayrollView: React.FC = () => {
  const [staff, setStaff] = useState<any[]>([]);
  const [attendance, setAttendance] = useState<any[]>([]);
  const [payroll, setPayroll] = useState<any[]>([]);
  const [msg, setMsg] = useState('');

  const loadAll = useCallback(async () => {
    const [st, at, py] = await Promise.all([
      apiFetch('/api/hr/staff'),
      apiFetch('/api/hr/attendance'),
      apiFetch('/api/hr/payroll'),
    ]);
    setStaff(st);
    setAttendance(at);
    setPayroll(py);
  }, []);

  useEffect(() => { loadAll(); }, [loadAll]);

  const recordShift = async (staffId: number, action: 'checkin' | 'checkout') => {
    setMsg('');
    try {
      const res = await apiFetch('/api/hr/attendance', {
        method: 'POST',
        body: JSON.stringify({ staffId, action }),
      });
      setMsg(res.message);
      loadAll();
    } catch (err: any) {
      setMsg(err.message);
    }
  };

  return (
    <div className="space-y-6">
      {msg && <div className="p-3 rounded-xl bg-cyan-500/15 border border-cyan-500/40 text-cyan-200 text-xs font-semibold">{msg}</div>}

      {/* Live Attendance Station */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
        <h3 className="text-sm font-bold text-white mb-3 flex items-center gap-2"><Clock className="w-4 h-4 text-cyan-400" /> Chấm công Ca làm việc Hôm nay & Tự động tính lương</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-3">
          {staff.map((s) => (
            <div key={s.staffId} className="p-4 rounded-2xl bg-slate-950 border border-slate-800 flex items-center justify-between gap-2 text-xs">
              <div>
                <div className="font-mono text-cyan-400 font-bold">{s.staffCode} • {s.department.name}</div>
                <div className="text-white font-bold text-sm">{s.fullName}</div>
                <div className="text-slate-400">{s.role.name} ({formatVnd(s.role.baseHourlyRate)}/h)</div>
              </div>
              <div className="flex flex-col gap-1.5">
                <button onClick={() => recordShift(s.staffId, 'checkin')} className="px-2.5 py-1 rounded-lg bg-emerald-600/20 border border-emerald-500/40 text-emerald-300 font-bold hover:bg-emerald-600 hover:text-white cursor-pointer">Vào ca</button>
                <button onClick={() => recordShift(s.staffId, 'checkout')} className="px-2.5 py-1 rounded-lg bg-indigo-600/20 border border-indigo-500/40 text-indigo-300 font-bold hover:bg-indigo-600 hover:text-white cursor-pointer">Ra ca</button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Payroll Summary */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <div className="xl:col-span-7 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3 flex items-center gap-2"><UserCheck className="w-4 h-4 text-emerald-400" /> Bảng Tổng hợp Công & Lương Thực lĩnh</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-xs text-left">
              <thead className="text-slate-400 border-b border-slate-800">
                <tr>
                  <th className="py-2">Nhân viên</th>
                  <th>Chức vụ</th>
                  <th>Số ca</th>
                  <th>Đi trễ</th>
                  <th>Tổng giờ</th>
                  <th className="text-right">Thực lĩnh</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/70">
                {payroll.map((p) => (
                  <tr key={p.staffId}>
                    <td className="py-2.5 font-bold text-white">{p.staffCode} - {p.fullName}</td>
                    <td className="text-slate-300">{p.role}</td>
                    <td>{p.shiftsWorked}</td>
                    <td className={p.lateCount > 0 ? 'text-rose-400 font-bold' : 'text-slate-400'}>{p.lateCount}</td>
                    <td className="text-cyan-400 font-bold">{p.totalHours}h</td>
                    <td className="text-right text-emerald-400 font-extrabold">{formatVnd(p.totalPay)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="xl:col-span-5 bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3">Nhật ký Chấm công chi tiết</h3>
          <div className="space-y-2 max-h-72 overflow-y-auto text-xs">
            {attendance.map((a) => (
              <div key={a.attendanceId} className="p-2.5 rounded-xl bg-slate-950 border border-slate-800 flex justify-between items-center">
                <div>
                  <div className="font-bold text-white">{a.staffName} <span className="text-[10px] text-slate-400">({new Date(a.workDate).toLocaleDateString('vi-VN')})</span></div>
                  <div className="text-[11px] text-slate-400">{a.status} • {a.workedHours}h • {a.note}</div>
                </div>
                <div className="font-bold text-emerald-400">{formatVnd(a.calculatedPay)}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

// ===================== 7. FINANCIAL REPORTS & EXPORT CSV / PRINT A4 =====================
export const ReportsView: React.FC<{ lang: Lang }> = ({ lang }) => {
  const t = dict[lang];
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    apiFetch('/api/reports/analytics').then(setData).catch(console.error);
  }, []);

  if (!data) return <div className="p-8 text-slate-400 text-sm">Đang tổng hợp báo cáo...</div>;
  const { financialSummary, spacePerformance, topPantry, topMembers } = data;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3 no-print">
        <div>
          <h2 className="text-lg font-extrabold text-white">Báo cáo Tài chính & Hiệu suất Khai thác NexSpace</h2>
          <p className="text-xs text-slate-400">Số liệu thời gian thực từ SQL Server Views & Tổng hợp hóa đơn</p>
        </div>
        <div className="flex gap-2">
          <button
            onClick={() => downloadFile('/api/reports/export/bookings-csv', 'NexSpace_Bookings_Report.csv')}
            className="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
          >
            <Download className="w-4 h-4" /> {t.exportCsv}
          </button>
          <button
            onClick={() => window.print()}
            className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
          >
            <Printer className="w-4 h-4" /> {t.printReport}
          </button>
        </div>
      </div>

      {/* P&L Cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="print-card bg-slate-900/80 border border-slate-800 rounded-2xl p-4">
          <div className="text-xs text-slate-400">Tổng Doanh thu Gộp</div>
          <div className="text-xl font-extrabold text-emerald-400 mt-1">{formatVnd(financialSummary.grossRevenue)}</div>
          <div className="text-[11px] text-slate-400">Gồm phụ phí Overtime: {formatVnd(financialSummary.totalOvertimeRev)}</div>
        </div>
        <div className="print-card bg-slate-900/80 border border-slate-800 rounded-2xl p-4">
          <div className="text-xs text-slate-400">Chi phí Lương nhân sự</div>
          <div className="text-xl font-extrabold text-amber-400 mt-1">{formatVnd(financialSummary.totalPayroll)}</div>
        </div>
        <div className="print-card bg-slate-900/80 border border-slate-800 rounded-2xl p-4">
          <div className="text-xs text-slate-400">Chi phí Bảo trì thiết bị</div>
          <div className="text-xl font-extrabold text-rose-400 mt-1">{formatVnd(financialSummary.totalMaintenanceCost)}</div>
        </div>
        <div className="print-card bg-slate-900/80 border border-indigo-500/40 rounded-2xl p-4">
          <div className="text-xs text-slate-400">Lợi nhuận Ước tính</div>
          <div className="text-xl font-extrabold text-cyan-400 mt-1">{formatVnd(financialSummary.estimatedProfit)}</div>
        </div>
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-2 gap-5">
        <div className="print-card bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
          <h3 className="text-sm font-bold text-white mb-3">Hiệu suất Khai thác theo Không gian</h3>
          <table className="w-full text-xs text-left">
            <thead className="text-slate-400 border-b border-slate-800">
              <tr><th className="py-2">Mã / Tên</th><th>Lượt đặt</th><th>Tổng giờ</th><th className="text-right">Doanh thu</th></tr>
            </thead>
            <tbody className="divide-y divide-slate-800/70">
              {spacePerformance.map((sp: any) => (
                <tr key={sp.spaceCode}>
                  <td className="py-2 font-bold text-white">{sp.spaceCode} - {sp.name}</td>
                  <td>{sp.bookingCount}</td>
                  <td>{sp.totalHours}h</td>
                  <td className="text-right text-emerald-400 font-bold">{formatVnd(sp.revenue)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="print-card bg-slate-900/80 border border-slate-800 rounded-3xl p-5 space-y-5">
          <div>
            <h3 className="text-sm font-bold text-white mb-2">Top Thực đơn Pantry Bán chạy</h3>
            <table className="w-full text-xs text-left">
              <thead className="text-slate-400 border-b border-slate-800">
                <tr><th className="py-1.5">Tên món</th><th>Số lượng</th><th className="text-right">Doanh thu</th></tr>
              </thead>
              <tbody className="divide-y divide-slate-800/70">
                {topPantry.map((it: any) => (
                  <tr key={it.itemCode}>
                    <td className="py-1.5 text-white font-medium">{it.name}</td>
                    <td>{it.quantitySold}</td>
                    <td className="text-right text-cyan-400 font-bold">{formatVnd(it.revenue)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div>
            <h3 className="text-sm font-bold text-white mb-2">Bảng xếp hạng Thành viên VIP</h3>
            <div className="space-y-1.5 text-xs">
              {topMembers.slice(0, 5).map((m: any, i: number) => (
                <div key={m.memberCode} className="flex justify-between items-center py-1 border-b border-slate-800/60">
                  <span><strong className="text-amber-400">#{i + 1}</strong> {m.fullName} ({m.tierName})</span>
                  <span className="font-bold text-white">{m.points.toLocaleString()} pts</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

// ===================== 8. ADMIN: DYNAMIC RBAC MATRIX + PARAMETERS + BACKUP/RESTORE =====================
export const AdminSettingsView: React.FC = () => {
  const [matrix, setMatrix] = useState<any>(null);
  const [params, setParams] = useState<any[]>([]);
  const [msg, setMsg] = useState('');

  const loadAll = useCallback(async () => {
    const [mx, pr] = await Promise.all([
      apiFetch('/api/admin/rbac-matrix'),
      apiFetch('/api/admin/parameters'),
    ]);
    setMatrix(mx);
    setParams(pr);
  }, []);

  useEffect(() => { loadAll(); }, [loadAll]);

  const hasPerm = (roleId: number, featureId: number) => {
    return matrix?.permissions?.some((p: any) => p.roleId === roleId && p.featureId === featureId && p.canView);
  };

  const togglePerm = async (roleId: number, featureId: number) => {
    const current = hasPerm(roleId, featureId);
    await apiFetch('/api/admin/rbac-matrix', {
      method: 'PUT',
      body: JSON.stringify({ roleId, featureId, canView: !current, canEdit: !current }),
    });
    setMsg('Đã lưu phân quyền động vào SQL Server!');
    loadAll();
  };

  const saveParam = async (paramKey: string, paramValue: string) => {
    await apiFetch('/api/admin/parameters', {
      method: 'PUT',
      body: JSON.stringify({ paramKey, paramValue }),
    });
    setMsg(`Đã cập nhật tham số ${paramKey} = ${paramValue}`);
    loadAll();
  };

  const handleRestoreFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const res = await apiFetch('/api/admin/backup/restore-params', {
        method: 'POST',
        body: text,
      });
      setMsg(res.message);
      loadAll();
    } catch (err: any) {
      setMsg(err.message);
    }
  };

  if (!matrix) return <div className="p-8 text-slate-400 text-sm">Đang tải cấu hình hệ thống...</div>;

  return (
    <div className="space-y-6">
      {msg && (
        <div className="p-3 rounded-xl bg-emerald-500/15 border border-emerald-500/40 text-emerald-300 text-xs flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4" /> {msg}
        </div>
      )}

      {/* Dynamic RBAC Matrix */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-3xl p-5">
        <h3 className="text-sm font-bold text-white mb-1 flex items-center gap-2">
          <Shield className="w-4 h-4 text-indigo-400" /> Ma trận Phân quyền Động RBAC (Chức vụ × 15 Chức năng)
        </h3>
        <p className="text-xs text-slate-400 mb-4">Tích chọn/bỏ chọn để bật tắt quyền truy cập cho từng Chức vụ theo thời gian thực.</p>
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left border-collapse">
            <thead className="bg-slate-950 text-slate-300">
              <tr>
                <th className="p-2.5 border border-slate-800">Chức năng hệ thống</th>
                {matrix.roles.map((r: any) => (
                  <th key={r.roleId} className="p-2.5 border border-slate-800 text-center">{r.name}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {matrix.features.map((f: any) => (
                <tr key={f.featureId} className="hover:bg-slate-800/30">
                  <td className="p-2 border border-slate-800">
                    <div className="font-semibold text-white">{f.nameVi}</div>
                    <div className="text-[10px] text-slate-500 font-mono">{f.code}</div>
                  </td>
                  {matrix.roles.map((r: any) => {
                    const checked = hasPerm(r.roleId, f.featureId);
                    return (
                      <td key={r.roleId} className="p-2 border border-slate-800 text-center">
                        <input
                          type="checkbox"
                          checked={checked}
                          disabled={r.code === 'ADMIN' && f.code === 'ADMIN_RBAC'}
                          onChange={() => togglePerm(r.roleId, f.featureId)}
                          className="w-4 h-4 accent-indigo-500 cursor-pointer"
                        />
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* System Parameters + Backup/Restore */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <div className="xl:col-span-7 bg-slate-900/80 border border-slate-800 rounded-3xl p-5 space-y-3">
          <h3 className="text-sm font-bold text-white">Bảng Tham số Nghiệp vụ Động (SystemParameters)</h3>
          <div className="space-y-2.5">
            {params.map((p) => (
              <div key={p.paramKey} className="p-3 rounded-xl bg-slate-950 border border-slate-800 flex flex-wrap items-center justify-between gap-2 text-xs">
                <div>
                  <div className="font-mono font-bold text-cyan-400">{p.paramKey}</div>
                  <div className="text-slate-400 text-[11px]">{p.description}</div>
                </div>
                <div className="flex items-center gap-2">
                  <input
                    defaultValue={p.paramValue}
                    onBlur={(e) => {
                      if (e.target.value !== p.paramValue) saveParam(p.paramKey, e.target.value);
                    }}
                    className="w-24 px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-white text-right font-bold"
                  />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="xl:col-span-5 bg-slate-900/80 border border-slate-800 rounded-3xl p-5 space-y-4">
          <h3 className="text-sm font-bold text-white flex items-center gap-2"><Database className="w-4 h-4 text-emerald-400" /> Sao lưu & Phục hồi Dữ liệu</h3>
          <p className="text-xs text-slate-400 leading-relaxed">
            Xuất toàn bộ bản chụp dữ liệu cấu hình & nghiệp vụ của <strong>NexSpaceDB</strong> ra tệp JSON chuẩn để lưu trữ an toàn hoặc phục hồi nhanh bảng tham số hệ thống khi gặp sự cố.
          </p>
          <button
            onClick={() => downloadFile('/api/admin/backup/export', `NexSpaceDB_Backup_${new Date().toISOString().slice(0, 10)}.json`)}
            className="w-full py-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold flex items-center justify-center gap-2 cursor-pointer"
          >
            <Download className="w-4 h-4" /> Sao lưu dữ liệu ra tệp JSON (.json)
          </button>

          <label className="w-full py-3 rounded-xl bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-200 text-xs font-bold flex items-center justify-center gap-2 cursor-pointer">
            <Upload className="w-4 h-4 text-cyan-400" /> Chọn tệp Backup JSON để Phục hồi Tham số
            <input type="file" accept=".json" onChange={handleRestoreFile} className="hidden" />
          </label>
        </div>
      </div>
    </div>
  );
};
