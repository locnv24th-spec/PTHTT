import React, { useEffect, useState, useCallback } from 'react';
import { QRCodeSVG } from 'qrcode.react';
import { Calendar, Clock, Users, Sparkles, CheckCircle2, AlertTriangle, Wrench, X, Tag, Cpu, Coins } from 'lucide-react';
import { apiFetch } from '../api';
import type { AuthUser, FloorplanSpace, PriceQuote } from '../types';
import { dict, formatVnd, type Lang } from '../i18n';

interface Props {
  user: AuthUser;
  lang: Lang;
  refreshTrigger: number;
  onBooked?: () => void;
}

function toLocalDateTimeInput(d: Date): string {
  const pad = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

export const Floorplan2D: React.FC<Props> = ({ user, lang, refreshTrigger, onBooked }) => {
  const t = dict[lang];
  const [floorLevel, setFloorLevel] = useState<number>(1);
  const [startTime, setStartTime] = useState<string>(() => {
    const d = new Date();
    d.setMinutes(0, 0, 0);
    return toLocalDateTimeInput(d);
  });
  const [durationHours, setDurationHours] = useState<number>(2);
  const [spaces, setSpaces] = useState<FloorplanSpace[]>([]);
  const [selected, setSelected] = useState<FloorplanSpace | null>(null);
  const [equipmentList, setEquipmentList] = useState<any[]>([]);
  const [members, setMembers] = useState<any[]>([]);
  const [selectedMemberId, setSelectedMemberId] = useState<number>(user.accountType === 'member' ? user.userId : 1);
  const [selectedEq, setSelectedEq] = useState<Record<number, number>>({});
  const [promoCode, setPromoCode] = useState('');
  const [useCredits, setUseCredits] = useState<number>(0);
  const [notes, setNotes] = useState('');
  const [quote, setQuote] = useState<PriceQuote | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');
  const [createdPass, setCreatedPass] = useState<any | null>(null);

  const computedEndTime = useCallback(() => {
    const s = new Date(startTime);
    s.setMinutes(s.getMinutes() + Math.round(durationHours * 60));
    return toLocalDateTimeInput(s);
  }, [startTime, durationHours]);

  const loadFloorplan = useCallback(async () => {
    try {
      const endStr = computedEndTime();
      const res = await apiFetch<{ spaces: FloorplanSpace[] }>(
        `/api/spaces/floorplan?branchId=1&floorLevel=${floorLevel}&startTime=${encodeURIComponent(startTime)}&endTime=${encodeURIComponent(endStr)}`
      );
      setSpaces(res.spaces);
      setSelected((prev) => (prev ? res.spaces.find((x) => x.spaceId === prev.spaceId) || null : null));
    } catch (err) {
      console.error(err);
    }
  }, [floorLevel, startTime, computedEndTime]);

  useEffect(() => {
    loadFloorplan();
  }, [loadFloorplan, refreshTrigger]);

  useEffect(() => {
    apiFetch('/api/equipment').then(setEquipmentList).catch(() => {});
    if (user.accountType === 'staff') {
      apiFetch('/api/members').then((list) => {
        setMembers(list);
        if (list.length > 0) setSelectedMemberId(list[0].memberId);
      }).catch(() => {});
    }
  }, [user.accountType]);

  // Tính báo giá tự động mỗi khi chọn không gian hoặc thay đổi tùy chọn
  useEffect(() => {
    if (!selected || selected.liveStatus !== 'Available') {
      setQuote(null);
      return;
    }
    const eqItems = Object.entries(selectedEq)
      .filter(([, q]) => q > 0)
      .map(([id, q]) => ({ equipmentId: Number(id), quantity: q }));

    apiFetch<PriceQuote>('/api/bookings/quote', {
      method: 'POST',
      body: JSON.stringify({
        spaceId: selected.spaceId,
        memberId: selectedMemberId,
        startTime,
        endTime: computedEndTime(),
        promotionCode: promoCode || null,
        useCredits,
        equipmentItems: eqItems,
      }),
    })
      .then((q) => { setQuote(q); setError(''); })
      .catch((err) => setError(err.message));
  }, [selected, selectedMemberId, startTime, durationHours, promoCode, useCredits, selectedEq, computedEndTime]);

  const handleBook = async () => {
    if (!selected) return;
    setSubmitting(true);
    setError('');
    try {
      const eqItems = Object.entries(selectedEq)
        .filter(([, q]) => q > 0)
        .map(([id, q]) => ({ equipmentId: Number(id), quantity: q }));

      const res = await apiFetch('/api/bookings', {
        method: 'POST',
        body: JSON.stringify({
          spaceId: selected.spaceId,
          memberId: selectedMemberId,
          startTime,
          endTime: computedEndTime(),
          promotionCode: promoCode || null,
          useCredits,
          notes,
          equipmentItems: eqItems,
        }),
      });
      setCreatedPass({ ...res, spaceName: selected.name, spaceCode: selected.spaceCode, startTime, endTime: computedEndTime() });
      setPromoCode('');
      setUseCredits(0);
      setSelectedEq({});
      setNotes('');
      await loadFloorplan();
      onBooked?.();
    } catch (err: any) {
      setError(err.message || 'Không thể đặt chỗ.');
    } finally {
      setSubmitting(false);
    }
  };

  const statusFill = (st: FloorplanSpace['liveStatus']) => {
    switch (st) {
      case 'Available': return { fill: 'rgba(16, 185, 129, 0.18)', stroke: '#10b981', badge: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40' };
      case 'Reserved': return { fill: 'rgba(245, 158, 11, 0.22)', stroke: '#f59e0b', badge: 'bg-amber-500/20 text-amber-300 border-amber-500/40' };
      case 'Occupied': return { fill: 'rgba(244, 63, 94, 0.24)', stroke: '#f43f5e', badge: 'bg-rose-500/20 text-rose-300 border-rose-500/40' };
      case 'Maintenance': return { fill: 'rgba(100, 116, 139, 0.28)', stroke: '#94a3b8', badge: 'bg-slate-500/25 text-slate-300 border-slate-500/40' };
    }
  };

  const activeMemberObj = user.accountType === 'member'
    ? { creditHoursBalance: user.creditHoursBalance, fullName: user.fullName }
    : members.find((m) => m.memberId === selectedMemberId);

  return (
    <div className="space-y-5">
      {/* Control Bar */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-2">
          {[1, 2].map((fl) => (
            <button
              key={fl}
              onClick={() => { setFloorLevel(fl); setSelected(null); }}
              className={`px-4 py-2 rounded-xl text-xs font-bold transition cursor-pointer ${
                floorLevel === fl
                  ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-600/30'
                  : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
              }`}
            >
              {t.floor} {fl} {fl === 1 ? '(Desk / Meeting / Galaxy Hall)' : '(VIP Nebula / Sky Workshop)'}
            </button>
          ))}
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <div className="flex items-center gap-2 bg-slate-950 border border-slate-800 rounded-xl px-3 py-1.5">
            <Calendar className="w-4 h-4 text-cyan-400" />
            <input
              type="datetime-local"
              value={startTime}
              onChange={(e) => setStartTime(e.target.value)}
              className="bg-transparent text-xs text-white focus:outline-none"
            />
          </div>
          <div className="flex items-center gap-2 bg-slate-950 border border-slate-800 rounded-xl px-3 py-1.5">
            <Clock className="w-4 h-4 text-indigo-400" />
            <select
              value={durationHours}
              onChange={(e) => setDurationHours(Number(e.target.value))}
              className="bg-transparent text-xs text-white focus:outline-none cursor-pointer"
            >
              {[1, 2, 3, 4, 6, 8].map((h) => (
                <option key={h} value={h} className="bg-slate-900">{h} {t.hour}</option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* Legend */}
      <div className="flex flex-wrap items-center gap-4 text-xs px-1">
        <span className="flex items-center gap-1.5 text-emerald-300"><span className="w-3 h-3 rounded bg-emerald-500/40 border border-emerald-400" /> {t.available}</span>
        <span className="flex items-center gap-1.5 text-amber-300"><span className="w-3 h-3 rounded bg-amber-500/40 border border-amber-400" /> {t.reserved}</span>
        <span className="flex items-center gap-1.5 text-rose-300"><span className="w-3 h-3 rounded bg-rose-500/40 border border-rose-400" /> {t.occupied}</span>
        <span className="flex items-center gap-1.5 text-slate-300"><span className="w-3 h-3 rounded bg-slate-500/40 border border-slate-400" /> {t.maintenance}</span>
      </div>

      {/* Main Split: 2D SVG Map + Right Booking Drawer */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <div className="xl:col-span-8 bg-slate-900/70 border border-slate-800 rounded-3xl p-4 overflow-x-auto">
          <svg viewBox="0 0 1000 560" className="w-full min-w-[680px] h-auto rounded-2xl bg-slate-950 border border-slate-800">
            <defs>
              <pattern id="grid2d" width="25" height="25" patternUnits="userSpaceOnUse">
                <path d="M 25 0 L 0 0 0 25" fill="none" stroke="rgba(148,163,184,0.07)" strokeWidth="1" />
              </pattern>
              <pattern id="diagHatch" width="8" height="8" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">
                <line x1="0" y1="0" x2="0" y2="8" stroke="rgba(148,163,184,0.28)" strokeWidth="2" />
              </pattern>
            </defs>
            <rect width="1000" height="560" fill="url(#grid2d)" />

            {/* Architectural Zone Headers */}
            <text x="40" y="42" fill="#64748b" fontSize="12" fontWeight="700" letterSpacing="1.5">
              {floorLevel === 1 ? 'NEXSPACE Q1 — TẦNG 1: WORKSPACE & GALAXY EVENT HUB' : 'NEXSPACE Q1 — TẦNG 2: VIP EXECUTIVE & SKY WORKSHOP'}
            </text>
            {floorLevel === 1 && (
              <>
                <rect x="25" y="52" width="345" height="330" rx="16" fill="none" stroke="rgba(6,182,212,0.2)" strokeDasharray="6 4" />
                <rect x="395" y="52" width="575" height="185" rx="16" fill="none" stroke="rgba(139,92,246,0.2)" strokeDasharray="6 4" />
                <text x="38" y="266" fill="#475569" fontSize="11" fontWeight="600">DEDICATED PRO ZONE</text>
                <text x="820" y="542" fill="#475569" fontSize="11" fontWeight="600">☕ SMART PANTRY BAR</text>
              </>
            )}

            {/* Spaces Interactive Nodes */}
            {spaces.map((sp) => {
              const st = statusFill(sp.liveStatus);
              const isSel = selected?.spaceId === sp.spaceId;
              return (
                <g
                  key={sp.spaceId}
                  onClick={() => setSelected(sp)}
                  className="cursor-pointer transition-opacity hover:opacity-95"
                >
                  <rect
                    x={sp.posX}
                    y={sp.posY}
                    width={sp.width}
                    height={sp.height}
                    rx={14}
                    fill={sp.liveStatus === 'Maintenance' ? 'url(#diagHatch)' : st.fill}
                    stroke={isSel ? '#38bdf8' : st.stroke}
                    strokeWidth={isSel ? 3.5 : 1.8}
                  />
                  {/* Color Accent Dot */}
                  <circle cx={sp.posX + 16} cy={sp.posY + 18} r={5} fill={st.stroke} />
                  <text x={sp.posX + 27} y={sp.posY + 22} fill="#f8fafc" fontSize="12" fontWeight="700">
                    {sp.spaceCode}
                  </text>
                  <text x={sp.posX + 14} y={sp.posY + 42} fill="#cbd5e1" fontSize="11" fontWeight="500">
                    {sp.name.length > 18 ? sp.name.slice(0, 17) + '…' : sp.name}
                  </text>
                  {sp.height >= 80 && (
                    <text x={sp.posX + 14} y={sp.posY + 60} fill="#94a3b8" fontSize="10">
                      👥 {sp.capacity} • {formatVnd(sp.hourlyRate)}/h
                    </text>
                  )}
                  {sp.currentBooking && sp.height >= 110 && (
                    <text x={sp.posX + 14} y={sp.posY + sp.height - 14} fill="#fde68a" fontSize="10" fontWeight="600">
                      ● {sp.currentBooking.memberName} ({sp.currentBooking.bookingCode})
                    </text>
                  )}
                </g>
              );
            })}
          </svg>
        </div>

        {/* Right Detail & Booking Panel */}
        <div className="xl:col-span-4 bg-slate-900/80 border border-slate-800 rounded-3xl p-5 flex flex-col justify-between">
          {!selected ? (
            <div className="h-full flex flex-col items-center justify-center text-center py-14 text-slate-400">
              <Sparkles className="w-10 h-10 text-indigo-400 mb-3 opacity-80" />
              <p className="text-sm font-semibold text-slate-200">Chọn một vị trí trên Bản đồ 2D</p>
              <p className="text-xs mt-1 max-w-xs">
                Nhấp vào bất kỳ Bàn làm việc, Phòng họp, Studio hoặc Hội trường nào để xem tiện ích, báo giá động và đặt chỗ tức thời.
              </p>
            </div>
          ) : (
            <div className="space-y-4">
              <div className="flex items-start justify-between gap-2">
                <div>
                  <span className="text-xs font-bold text-cyan-400">{selected.spaceCode} • {lang === 'vi' ? selected.spaceTypeNameVi : selected.spaceTypeNameEn}</span>
                  <h3 className="text-lg font-extrabold text-white mt-0.5">{selected.name}</h3>
                </div>
                <span className={`px-2.5 py-1 rounded-full border text-[11px] font-bold ${statusFill(selected.liveStatus).badge}`}>
                  {selected.liveStatus}
                </span>
              </div>

              <div className="grid grid-cols-2 gap-2 text-xs">
                <div className="p-2.5 rounded-xl bg-slate-950 border border-slate-800">
                  <span className="text-slate-400">{t.capacity}:</span>{' '}
                  <strong className="text-white">{selected.capacity} {t.people}</strong>
                </div>
                <div className="p-2.5 rounded-xl bg-slate-950 border border-slate-800">
                  <span className="text-slate-400">Giá gốc:</span>{' '}
                  <strong className="text-emerald-400">{formatVnd(selected.hourlyRate)}/h</strong>
                </div>
              </div>

              {selected.amenities && (
                <div className="text-xs text-slate-300 bg-slate-950/60 border border-slate-800 rounded-xl p-2.5">
                  ✨ {selected.amenities}
                </div>
              )}

              {selected.liveStatus !== 'Available' ? (
                <div className="p-4 rounded-2xl bg-amber-500/10 border border-amber-500/30 space-y-2">
                  <div className="flex items-center gap-2 text-amber-300 text-xs font-bold">
                    {selected.liveStatus === 'Maintenance' ? <Wrench className="w-4 h-4" /> : <AlertTriangle className="w-4 h-4" />}
                    {selected.liveStatus === 'Maintenance'
                      ? 'Không gian đang tạm khóa để bảo trì kỹ thuật'
                      : 'Không gian đã có lịch trong khung giờ này'}
                  </div>
                  {selected.currentBooking && (
                    <div className="text-xs text-slate-300 space-y-1">
                      <div>Khách: <strong>{selected.currentBooking.memberName}</strong></div>
                      <div>Mã đơn: <code className="text-cyan-300">{selected.currentBooking.bookingCode}</code></div>
                      <div>QR Token: <code className="text-amber-300">{selected.currentBooking.qrToken}</code></div>
                    </div>
                  )}
                </div>
              ) : (
                <div className="space-y-3">
                  {user.accountType === 'staff' && members.length > 0 && (
                    <div>
                      <label className="block text-xs text-slate-400 mb-1 flex items-center gap-1"><Users className="w-3.5 h-3.5" /> Chọn Khách hàng đặt hộ</label>
                      <select
                        value={selectedMemberId}
                        onChange={(e) => { setSelectedMemberId(Number(e.target.value)); setUseCredits(0); }}
                        className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white"
                      >
                        {members.map((m) => (
                          <option key={m.memberId} value={m.memberId}>
                            {m.memberCode} - {m.fullName} ({m.tier.name} • {m.creditHoursBalance}h Credit)
                          </option>
                        ))}
                      </select>
                    </div>
                  )}

                  {/* Thuê thiết bị đi kèm */}
                  <div>
                    <label className="block text-xs text-slate-400 mb-1 flex items-center gap-1"><Cpu className="w-3.5 h-3.5" /> Thuê thêm thiết bị sự kiện</label>
                    <div className="max-h-28 overflow-y-auto space-y-1.5 pr-1">
                      {equipmentList.filter((e) => e.conditionStatus !== 'UnderMaintenance').map((eq) => (
                        <div key={eq.equipmentId} className="flex items-center justify-between text-xs bg-slate-950 border border-slate-800 rounded-lg px-2.5 py-1.5">
                          <div>
                            <div className="text-slate-200 font-medium">{eq.name}</div>
                            <div className="text-[10px] text-slate-400">{formatVnd(eq.hourlyRentalRate)}/h</div>
                          </div>
                          <input
                            type="number"
                            min={0}
                            max={eq.availableQuantity}
                            value={selectedEq[eq.equipmentId] || 0}
                            onChange={(e) => setSelectedEq({ ...selectedEq, [eq.equipmentId]: Number(e.target.value) })}
                            className="w-12 text-center bg-slate-900 border border-slate-700 rounded-lg py-0.5 text-white"
                          />
                        </div>
                      ))}
                    </div>
                  </div>

                  {/* Voucher & Credit */}
                  <div className="grid grid-cols-2 gap-2">
                    <div>
                      <label className="block text-[11px] text-slate-400 mb-1 flex items-center gap-1"><Tag className="w-3 h-3" /> Mã Voucher</label>
                      <input
                        value={promoCode}
                        onChange={(e) => setPromoCode(e.target.value.toUpperCase())}
                        placeholder="WELCOME15 / PROMEET20"
                        className="w-full px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white uppercase"
                      />
                    </div>
                    <div>
                      <label className="block text-[11px] text-slate-400 mb-1 flex items-center gap-1">
                        <Coins className="w-3 h-3 text-amber-400" /> Dùng Credit (còn {activeMemberObj?.creditHoursBalance ?? 0}h)
                      </label>
                      <input
                        type="number"
                        step="0.5"
                        min={0}
                        max={Math.min(activeMemberObj?.creditHoursBalance ?? 0, durationHours)}
                        value={useCredits}
                        onChange={(e) => setUseCredits(Number(e.target.value))}
                        className="w-full px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-white"
                      />
                    </div>
                  </div>

                  {/* Live Quote Breakdown */}
                  {quote && (
                    <div className="p-3.5 rounded-2xl bg-indigo-950/40 border border-indigo-500/30 space-y-1.5 text-xs">
                      <div className="flex justify-between text-slate-300">
                        <span>Tiền không gian ({quote.hours}h × {quote.multiplierApplied}):</span>
                        <span>{formatVnd(quote.baseAmount)}</span>
                      </div>
                      {quote.pricingRuleName && (
                        <div className="text-[11px] text-amber-300">⚡ Áp dụng giá động: {quote.pricingRuleName}</div>
                      )}
                      {quote.equipmentAmount > 0 && (
                        <div className="flex justify-between text-slate-300">
                          <span>Thiết bị thuê kèm:</span>
                          <span>{formatVnd(quote.equipmentAmount)}</span>
                        </div>
                      )}
                      {quote.discountAmount > 0 && (
                        <div className="flex justify-between text-emerald-400">
                          <span>Chiết khấu (VIP / Voucher):</span>
                          <span>-{formatVnd(quote.discountAmount)}</span>
                        </div>
                      )}
                      {quote.creditDeductionAmount > 0 && (
                        <div className="flex justify-between text-cyan-400">
                          <span>Quy đổi {quote.creditsUsed}h Credit:</span>
                          <span>-{formatVnd(quote.creditDeductionAmount)}</span>
                        </div>
                      )}
                      {quote.promoMessage && <div className="text-[11px] text-cyan-300">{quote.promoMessage}</div>}
                      <div className="pt-2 border-t border-indigo-500/30 flex justify-between items-center text-sm font-extrabold text-white">
                        <span>Tổng thanh toán:</span>
                        <span className="text-emerald-400">{formatVnd(quote.totalAmount)}</span>
                      </div>
                    </div>
                  )}

                  {error && <div className="p-2.5 rounded-xl bg-rose-500/15 border border-rose-500/40 text-rose-300 text-xs">{error}</div>}

                  <button
                    onClick={handleBook}
                    disabled={submitting || !quote}
                    className="w-full py-3 rounded-xl bg-gradient-to-r from-emerald-600 to-cyan-600 hover:from-emerald-500 hover:to-cyan-500 text-white font-bold text-xs flex items-center justify-center gap-2 shadow-lg shadow-emerald-600/20 transition cursor-pointer disabled:opacity-50"
                  >
                    <CheckCircle2 className="w-4 h-4" />
                    {submitting ? 'Đang xử lý...' : t.confirmBooking}
                  </button>
                </div>
              )}
            </div>
          )}
        </div>
      </div>

      {/* Modal QR Pass sau khi đặt thành công */}
      {createdPass && (
        <div className="fixed inset-0 z-50 bg-black/75 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-slate-900 border border-slate-700 rounded-3xl p-6 max-w-sm w-full text-center space-y-4 shadow-2xl relative">
            <button onClick={() => setCreatedPass(null)} className="absolute top-4 right-4 text-slate-400 hover:text-white cursor-pointer">
              <X className="w-5 h-5" />
            </button>
            <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 text-xs font-bold">
              <CheckCircle2 className="w-4 h-4" /> Đặt chỗ thành công!
            </div>
            <h3 className="text-xl font-extrabold text-white">NEXSPACE QR PASS</h3>
            <div className="bg-white p-4 rounded-2xl inline-block mx-auto">
              <QRCodeSVG value={createdPass.qrToken} size={170} />
            </div>
            <div className="space-y-1 text-xs text-slate-300">
              <div className="text-base font-bold text-cyan-400 font-mono">{createdPass.qrToken}</div>
              <div>Mã đơn: <strong>{createdPass.bookingCode}</strong></div>
              <div>Không gian: <strong>{createdPass.spaceCode} — {createdPass.spaceName}</strong></div>
              <div>Tổng tiền: <strong className="text-emerald-400">{formatVnd(createdPass.totalAmount)}</strong></div>
            </div>
            <p className="text-[11px] text-slate-400">Xuất trình mã QR này tại quầy lễ tân để Check-in tự động.</p>
            <button onClick={() => setCreatedPass(null)} className="w-full py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">
              Đóng
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
