import React, { useEffect, useState, useCallback, useMemo } from 'react';
import {
  Gauge, ShieldCheck, Sparkles, ArrowRight, Check, Calendar, CreditCard, Scale, BatteryCharging, MapPin, X,
  SlidersHorizontal, Search, Heart, Zap, Flame, Award, Printer, PhoneCall, Clock, QrCode, FileCheck2,
} from 'lucide-react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, Legend, CartesianGrid } from 'recharts';
import { QRCodeSVG } from 'qrcode.react';
import { apiFetch, formatBillion, formatVnd, type AuthUser } from '../api';
import { CompareAndFinanceSection } from './CompareAndFinanceSection';

interface Props {
  user: AuthUser | null;
  refreshTrigger: number;
  selectedModelIdExternal: number | null;
  clearSelectedExternal: () => void;
  onOpenAuth: () => void;
  onOpenAi: () => void;
}

type SortMode = 'ai_priority' | 'price_asc' | 'price_desc' | 'hp_desc' | 'range_desc';
type RegionKey = 'HCM' | 'HN' | 'PROVINCE';

const REGION_FEES: Record<RegionKey, { label: string; plateFee: number; iceTaxRate: number; inspectionAndIns: number }> = {
  HCM: { label: 'TP. Hồ Chí Minh', plateFee: 20_000_000, iceTaxRate: 0.10, inspectionAndIns: 2_440_000 },
  HN: { label: 'Hà Nội', plateFee: 20_000_000, iceTaxRate: 0.12, inspectionAndIns: 2_440_000 },
  PROVINCE: { label: 'Đà Nẵng & Tỉnh thành khác', plateFee: 2_000_000, iceTaxRate: 0.10, inspectionAndIns: 2_440_000 },
};

export const ShowroomPage: React.FC<Props> = ({
  user, refreshTrigger, selectedModelIdExternal, clearSelectedExternal, onOpenAuth, onOpenAi,
}) => {
  const [models, setModels] = useState<any[]>([]);
  const [meta, setMeta] = useState<any>({ showrooms: [], promotions: [] });
  const [chargers, setChargers] = useState<any[]>([]);
  const [heroIndex, setHeroIndex] = useState(0);

  // Advanced Luxury Storefront Filters & Smart Auto-Priority Sort
  const [fuelFilter, setFuelFilter] = useState<'All' | 'EV' | 'Hybrid' | 'Petrol'>('All');
  const [searchQuery, setSearchQuery] = useState('');
  const [sortMode, setSortMode] = useState<SortMode>('ai_priority');
  const [onlyReadyVin, setOnlyReadyVin] = useState(false);
  const [onlyWishlist, setOnlyWishlist] = useState(false);
  const [wishlist, setWishlist] = useState<number[]>(() => {
    try { return JSON.parse(localStorage.getItem('av_wishlist') || '[]'); } catch { return []; }
  });

  // Bespoke Configurator & Official Quotation State
  const [activeModel, setActiveModel] = useState<any | null>(null);
  const [selectedOptions, setSelectedOptions] = useState<Record<string, any>>({});
  const [selectedVinId, setSelectedVinId] = useState<number>(0);
  const [region, setRegion] = useState<RegionKey>('HCM');
  const [paymentType, setPaymentType] = useState<'Full' | 'Installment'>('Installment');
  const [loanMonths, setLoanMonths] = useState<number>(60);
  const [downPct, setDownPct] = useState<number>(20);
  const [promoCode, setPromoCode] = useState('');
  const [actionTab, setActionTab] = useState<'order' | 'testdrive'>('order');
  const [tdShowroomId, setTdShowroomId] = useState<number>(1);
  const [guestName, setGuestName] = useState('');
  const [guestPhone, setGuestPhone] = useState('');
  const [tdDate, setTdDate] = useState<string>(() => {
    const d = new Date(); d.setDate(d.getDate() + 1); d.setHours(10, 0, 0, 0);
    return d.toISOString().slice(0, 16);
  });
  const [modalFeedback, setModalFeedback] = useState<{ ok: boolean; msg: string; qr?: string; advisor?: string; tier?: string } | null>(null);
  const [quotationPrintOpen, setQuotationPrintOpen] = useState(false);

  // Private Concierge Lounge Section State
  const [conciergeName, setConciergeName] = useState('');
  const [conciergePhone, setConciergePhone] = useState('');
  const [conciergeEmail, setConciergeEmail] = useState('');
  const [conciergeModelId, setConciergeModelId] = useState<number>(1);
  const [conciergeShowroomId, setConciergeShowroomId] = useState<number>(1);
  const [conciergeType, setConciergeType] = useState<'TestDrive' | 'Consultation'>('TestDrive');
  const [conciergeNotes, setConciergeNotes] = useState('');
  const [conciergeSubmitting, setConciergeSubmitting] = useState(false);
  const [conciergeResult, setConciergeResult] = useState<any | null>(null);

  // TCO Comparator State
  const [tcoA, setTcoA] = useState<number>(1);
  const [tcoB, setTcoB] = useState<number>(6);
  const [annualKm, setAnnualKm] = useState<number>(20000);
  const [tcoData, setTcoData] = useState<any>(null);

  const loadShowroom = useCallback(async () => {
    const [m, mt, ch] = await Promise.all([
      apiFetch('/api/vehicles/models'),
      apiFetch('/api/vehicles/meta'),
      apiFetch('/api/servicecenter/charging-stations'),
    ]);
    setModels(m);
    setMeta(mt);
    setChargers(ch);
  }, []);

  useEffect(() => { loadShowroom(); }, [loadShowroom, refreshTrigger]);

  useEffect(() => {
    if (user) {
      setConciergeName(user.fullName);
      setConciergeEmail(user.email);
      setGuestName(user.fullName);
    }
  }, [user]);

  useEffect(() => {
    apiFetch(`/api/vehicles/tco-compare?modelAId=${tcoA}&modelBId=${tcoB}&annualKm=${annualKm}&years=5`)
      .then(setTcoData).catch(() => {});
  }, [tcoA, tcoB, annualKm]);

  const openConfigurator = useCallback((m: any, defaultTab: 'order' | 'testdrive' = 'order') => {
    setActiveModel(m);
    setActionTab(defaultTab);
    const defaultColor = m.trimOptions?.find((o: any) => o.optionType === 'Color');
    setSelectedOptions(defaultColor ? { Color: defaultColor } : {});
    setSelectedVinId(m.availableVins?.[0]?.inventoryId || 0);
    setPromoCode(m.fuelType === 'EV' ? 'EVGREEN50' : m.fuelType === 'Hybrid' ? 'HYBRIDVIP3' : 'AUTOVERSE20');
    setModalFeedback(null);
  }, []);

  useEffect(() => {
    if (selectedModelIdExternal && models.length > 0) {
      const found = models.find((x) => x.modelId === selectedModelIdExternal);
      if (found) openConfigurator(found);
      clearSelectedExternal();
    }
  }, [selectedModelIdExternal, models, clearSelectedExternal, openConfigurator]);

  const toggleWishlist = (modelId: number, e: React.MouseEvent) => {
    e.stopPropagation();
    setWishlist((prev) => {
      const next = prev.includes(modelId) ? prev.filter((id) => id !== modelId) : [...prev, modelId];
      localStorage.setItem('av_wishlist', JSON.stringify(next));
      return next;
    });
  };

  const featuredSlides = useMemo(() => {
    const feat = models.filter((m) => m.isFeatured);
    return feat.length > 0 ? feat.slice(0, 4) : models.slice(0, 4);
  }, [models]);

  const heroCar = featuredSlides[heroIndex % Math.max(1, featuredSlides.length)];

  const displayedModels = useMemo(() => {
    const term = searchQuery.trim().toLowerCase();
    const filtered = models.filter((m) => {
      if (fuelFilter !== 'All' && m.fuelType !== fuelFilter) return false;
      if (onlyReadyVin && (m.availableCount || 0) === 0) return false;
      if (onlyWishlist && !wishlist.includes(m.modelId)) return false;
      if (term && !m.name.toLowerCase().includes(term) && !m.brand.name.toLowerCase().includes(term) && !m.modelCode.toLowerCase().includes(term)) {
        return false;
      }
      return true;
    });

    return [...filtered].sort((a, b) => {
      switch (sortMode) {
        case 'price_asc': return a.basePrice - b.basePrice;
        case 'price_desc': return b.basePrice - a.basePrice;
        case 'hp_desc': return b.horsepower - a.horsepower;
        case 'range_desc': return b.rangeKm - a.rangeKm;
        default: return (b.autoRecommendationScore || 0) - (a.autoRecommendationScore || 0);
      }
    });
  }, [models, fuelFilter, onlyReadyVin, onlyWishlist, wishlist, searchQuery, sortMode]);

  // Configurator Financial Calculations
  const optionsTotal = Object.values(selectedOptions).reduce((s: number, o: any) => s + (o?.priceDelta || 0), 0);
  const activeVin = activeModel?.availableVins?.find((v: any) => v.inventoryId === selectedVinId);
  const baseSelling = activeVin?.sellingPrice || activeModel?.basePrice || 0;
  const regCfg = REGION_FEES[region];
  const matchedPromo = meta.promotions?.find((p: any) => p.code === promoCode && p.isActive && (p.applicableFuelType === 'All' || p.applicableFuelType === activeModel?.fuelType));
  const promoDiscount = matchedPromo
    ? matchedPromo.discountAmount > 0 ? matchedPromo.discountAmount : Math.round(baseSelling * (matchedPromo.discountPercent || 0) / 100)
    : 0;
  const regTax = activeModel?.fuelType === 'EV' ? 0 : Math.round(baseSelling * regCfg.iceTaxRate);
  const estTotal = Math.max(0, baseSelling + optionsTotal - promoDiscount + regTax + regCfg.plateFee + regCfg.inspectionAndIns);
  const estLoanMonthly = (() => {
    const principal = estTotal * (1 - downPct / 100);
    const r = 0.085 / 12;
    return Math.round(principal * (r * Math.pow(1 + r, loanMonths)) / (Math.pow(1 + r, loanMonths) - 1));
  })();

  const handleDepositOrder = async () => {
    if (!user) { onOpenAuth(); return; }
    if (!selectedVinId) {
      setModalFeedback({ ok: false, msg: 'Phiên bản này hiện đang chờ lô VIN mới từ nhà máy. Quý khách vui lòng chuyển sang đặt lịch lái thử hoặc tư vấn riêng.' });
      return;
    }
    setModalFeedback(null);
    try {
      const res = await apiFetch('/api/sales/orders', {
        method: 'POST',
        body: JSON.stringify({
          inventoryId: selectedVinId,
          optionsPrice: optionsTotal,
          configuredOptionsJson: JSON.stringify(selectedOptions),
          promotionCode: promoCode || null,
          tradeInDeduction: 0,
          paymentType,
          loanTermMonths: paymentType === 'Installment' ? loanMonths : null,
          downPaymentPercent: downPct,
          sourcePlatform: 'Web',
        }),
      });
      setModalFeedback({
        ok: true,
        msg: `${res.message} Mã hợp đồng: ${res.orderCode} • Khoản cọc giữ VIN: ${formatVnd(res.depositAmount)} (Đã tự động chuyển vào Hàng đợi Ưu tiên SLA 15 phút).`,
      });
      loadShowroom();
    } catch (err: any) {
      setModalFeedback({ ok: false, msg: err.message });
    }
  };

  const handleModalTestDrive = async () => {
    setModalFeedback(null);
    try {
      if (user) {
        const res = await apiFetch('/api/sales/test-drives', {
          method: 'POST',
          body: JSON.stringify({
            modelId: activeModel.modelId,
            showroomId: tdShowroomId,
            scheduledAt: tdDate,
            sourcePlatform: 'Web',
            notes: `Đặt lịch trải nghiệm riêng ${activeModel.name} từ Configurator`,
          }),
        });
        setModalFeedback({ ok: true, msg: res.message, qr: res.qrCodeToken });
      } else {
        if (!guestName.trim() || !guestPhone.trim()) {
          setModalFeedback({ ok: false, msg: 'Vui lòng nhập Họ tên và Số điện thoại để nhận Thẻ QR Lái thử VIP.' });
          return;
        }
        const res = await apiFetch('/api/sales/concierge-booking', {
          method: 'POST',
          body: JSON.stringify({
            fullName: guestName,
            phone: guestPhone,
            email: null,
            modelId: activeModel.modelId,
            showroomId: tdShowroomId,
            requestType: 'TestDrive',
            scheduledAt: tdDate,
            budgetMax: estTotal,
            notes: `Khách đặt lịch lái thử ${activeModel.name} trực tuyến`,
            sourcePlatform: 'Web',
          }),
        });
        setModalFeedback({ ok: true, msg: res.message, qr: res.qrCodeToken, advisor: res.assignedAdvisor, tier: res.priorityTier });
      }
    } catch (err: any) {
      setModalFeedback({ ok: false, msg: err.message });
    }
  };

  const submitConciergeLounge = async (e: React.FormEvent) => {
    e.preventDefault();
    setConciergeSubmitting(true);
    setConciergeResult(null);
    try {
      const res = await apiFetch('/api/sales/concierge-booking', {
        method: 'POST',
        body: JSON.stringify({
          fullName: conciergeName,
          phone: conciergePhone,
          email: conciergeEmail || null,
          modelId: conciergeModelId,
          showroomId: conciergeShowroomId,
          requestType: conciergeType,
          scheduledAt: tdDate,
          budgetMax: models.find((m) => m.modelId === conciergeModelId)?.basePrice || null,
          notes: conciergeNotes,
          sourcePlatform: 'Web',
        }),
      });
      setConciergeResult(res);
    } catch (err: any) {
      setConciergeResult({ error: err.message });
    } finally {
      setConciergeSubmitting(false);
    }
  };

  const fuelBadge = (ft: string) =>
    ft === 'EV'
      ? 'bg-emerald-950/80 text-emerald-300 border-emerald-500/35'
      : ft === 'Hybrid'
      ? 'bg-cyan-950/80 text-cyan-200 border-cyan-400/35'
      : 'bg-[#1D1810]/90 text-[#F3D9A4] border-[#D4AF37]/40';

  const fuelLabel = (ft: string) =>
    ft === 'EV' ? 'PURE ELECTRIC 800V' : ft === 'Hybrid' ? 'PLUG-IN HYBRID' : 'TWIN-TURBO PETROL';

  return (
    <div className="space-y-20 pb-24">
      {/* 1. CINEMATIC EDITORIAL HERO WITH LIVE MODEL SWITCHER */}
      <section className="relative min-h-[600px] lg:min-h-[680px] flex flex-col justify-end overflow-hidden border-b border-white/10">
        <img
          src={heroCar?.imageUrl || '/images/hero-showroom.jpg'}
          alt={heroCar?.name || 'AutoVerse Atelier'}
          className="absolute inset-0 w-full h-full object-cover object-center transition-all duration-700 scale-[1.01]"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-[#060608] via-[#060608]/62 to-[#060608]/25" />
        <div className="absolute inset-0 bg-gradient-to-r from-[#060608]/95 via-[#060608]/55 to-transparent" />

        <div className="relative z-10 max-w-7xl mx-auto w-full px-6 pt-20 pb-12 lg:pb-16 space-y-8">
          <div className="max-w-3xl space-y-5">
            <div className="inline-flex items-center gap-2.5 px-4 py-1.5 rounded-full bg-black/55 backdrop-blur-md border border-[#D4AF37]/40 text-[#E5C78E] text-[10px] font-bold uppercase tracking-[0.26em]">
              <span>AutoVerse Bespoke Collection • 2026</span>
              {heroCar && <span className="text-zinc-500">|</span>}
              {heroCar && <span className="text-white">{heroCar.brand.name}</span>}
            </div>

            <h1 className="font-display text-4xl sm:text-5xl lg:text-6xl font-extrabold text-white tracking-tight leading-[1.06]">
              {heroCar ? (
                <>
                  {heroCar.name}
                  <span className="block font-serif-luxury italic font-semibold text-2xl sm:text-3xl text-[#E5C78E] mt-2 tracking-normal">
                    {heroCar.heroTagline}
                  </span>
                </>
              ) : (
                <>Tuyệt tác Di chuyển Thuần Điện &amp; Động cơ Hiệu năng cao.</>
              )}
            </h1>

            <p className="text-zinc-300 text-sm sm:text-base max-w-2xl leading-relaxed">
              Trải nghiệm chuẩn mực mua sắm ô tô hạng sang trực tuyến: Cấu hình cá nhân hóa theo từng <strong>số khung VIN thực tế tại Showroom</strong>, tính toán chi phí lăn bánh theo tỉnh thành, hoạch định TCO 5 năm cùng cố vấn <strong>AI Concierge</strong>.
            </p>

            <div className="flex flex-wrap items-center gap-3.5 pt-1">
              <button
                onClick={() => heroCar ? openConfigurator(heroCar, 'order') : undefined}
                className="px-7 py-3.5 rounded-full gold-gradient text-zinc-950 font-extrabold text-xs uppercase tracking-wider flex items-center gap-2 hover:brightness-105 transition cursor-pointer shadow-xl shadow-[#D4AF37]/15"
              >
                Tùy biến Cấu hình &amp; Báo giá <ArrowRight className="w-4 h-4" />
              </button>
              <button
                onClick={() => heroCar ? openConfigurator(heroCar, 'testdrive') : undefined}
                className="px-6 py-3.5 rounded-full bg-white/[0.08] hover:bg-white/[0.14] backdrop-blur-md border border-white/20 text-white font-semibold text-xs uppercase tracking-wider transition cursor-pointer"
              >
                Đặt lịch Lái thử Riêng tư
              </button>
              <button
                onClick={onOpenAi}
                className="px-5 py-3.5 rounded-full bg-black/55 hover:bg-black/75 border border-[#D4AF37]/35 text-[#E5C78E] font-semibold text-xs flex items-center gap-2 transition cursor-pointer"
              >
                <Sparkles className="w-3.5 h-3.5" /> Tư vấn AI 1:1
              </button>
            </div>
          </div>

          {/* Live Hero Telemetry & Flagship Selector Strip */}
          {heroCar && (
            <div className="pt-6 border-t border-white/10 grid grid-cols-1 lg:grid-cols-12 gap-6 items-end">
              <div className="lg:col-span-7 grid grid-cols-2 sm:grid-cols-4 gap-4">
                <div>
                  <div className="text-[10px] uppercase tracking-widest text-zinc-400">Công suất cực đại</div>
                  <div className="font-display text-2xl font-extrabold text-white mt-0.5">{heroCar.horsepower} <span className="text-xs font-normal text-zinc-400">HP</span></div>
                </div>
                <div>
                  <div className="text-[10px] uppercase tracking-widest text-zinc-400">Tăng tốc 0–100 km/h</div>
                  <div className="font-display text-2xl font-extrabold text-[#E5C78E] mt-0.5">{heroCar.zeroToHundredSec}<span className="text-xs font-normal">s</span></div>
                </div>
                <div>
                  <div className="text-[10px] uppercase tracking-widest text-zinc-400">Tầm hoạt động</div>
                  <div className="font-display text-2xl font-extrabold text-white mt-0.5">{heroCar.rangeKm} <span className="text-xs font-normal text-zinc-400">km</span></div>
                </div>
                <div>
                  <div className="text-[10px] uppercase tracking-widest text-zinc-400">Giá niêm yết tiêu chuẩn</div>
                  <div className="font-display text-2xl font-extrabold text-[#F3D9A4] mt-0.5">{formatBillion(heroCar.basePrice)}</div>
                </div>
              </div>

              <div className="lg:col-span-5 flex flex-wrap lg:justify-end gap-2">
                {featuredSlides.map((s, idx) => (
                  <button
                    key={s.modelId}
                    onClick={() => setHeroIndex(idx)}
                    className={`px-3.5 py-2 rounded-xl text-[11px] font-semibold border transition cursor-pointer ${
                      idx === heroIndex
                        ? 'bg-[#D4AF37]/20 border-[#D4AF37] text-white'
                        : 'bg-black/45 border-white/10 text-zinc-400 hover:text-white'
                    }`}
                  >
                    {s.name.split(' ').slice(0, 2).join(' ')}
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>

      {/* 2. ARCHITECTURAL BRAND COMMITMENTS */}
      <section className="max-w-7xl mx-auto px-6 -mt-8 relative z-20">
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {[
            { title: 'Kho Số khung VIN Minh bạch', desc: 'Tự động đề xuất số VIN tối ưu theo chuẩn FIFO & kiểm định Pin SoH 100%.', icon: <FileCheck2 className="w-5 h-5 text-[#D4AF37]" /> },
            { title: 'Đặc quyền 0% Trước bạ EV', desc: 'Áp dụng chính xác Nghị định 51/2025/NĐ-CP và biểu phí biển số từng tỉnh thành.', icon: <Award className="w-5 h-5 text-emerald-400" /> },
            { title: 'Auto-Priority SLA 15 Phút', desc: 'Cơ chế tự động chấm điểm ưu tiên & phân bổ Cố vấn riêng ngay khi đặt lịch.', icon: <Clock className="w-5 h-5 text-[#D4AF37]" /> },
            { title: 'Bảo hành Pin 10 Năm & 350kW', desc: 'Hạ tầng sạc siêu nhanh DC 800V và Xưởng dịch vụ chính hãng 5S toàn quốc.', icon: <BatteryCharging className="w-5 h-5 text-cyan-400" /> },
          ].map((item) => (
            <div key={item.title} className="luxury-card rounded-2xl p-5 flex items-start gap-3.5">
              <div className="p-2.5 rounded-xl bg-white/[0.04] border border-white/10 shrink-0">{item.icon}</div>
              <div>
                <div className="font-display font-bold text-white text-xs">{item.title}</div>
                <p className="text-[11px] text-zinc-400 mt-1 leading-relaxed">{item.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* 3. CURATED COLLECTION GALLERY WITH SEARCH, FILTERS & AUTO-PRIORITY SORT */}
      <section id="showroom-gallery" className="max-w-7xl mx-auto px-6 space-y-8">
        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-5">
          <div>
            <div className="text-[11px] uppercase tracking-[0.26em] text-[#D4AF37] font-bold">The Atelier Collection</div>
            <h2 className="font-display text-3xl lg:text-4xl font-extrabold text-white mt-1">Tuyển tập Xe Điện, Hybrid &amp; Xe Xăng Hạng Sang</h2>
          </div>

          {/* Powertrain Filter Pills */}
          <div className="flex flex-wrap gap-1.5 bg-[#0D0D11] p-1.5 rounded-2xl border border-white/10">
            {([
              { id: 'All', label: `Tất cả (${models.length})`, icon: null },
              { id: 'EV', label: 'Thuần Điện (EV)', icon: <Zap className="w-3.5 h-3.5" /> },
              { id: 'Hybrid', label: 'Hybrid (PHEV)', icon: <Sparkles className="w-3.5 h-3.5" /> },
              { id: 'Petrol', label: 'Động cơ Xăng (ICE)', icon: <Flame className="w-3.5 h-3.5" /> },
            ] as const).map((tab) => (
              <button
                key={tab.id}
                onClick={() => setFuelFilter(tab.id)}
                className={`px-4 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 transition cursor-pointer ${
                  fuelFilter === tab.id ? 'gold-gradient text-zinc-950' : 'text-zinc-400 hover:text-white'
                }`}
              >
                {tab.icon} {tab.label}
              </button>
            ))}
          </div>
        </div>

        {/* Search, Availability, Wishlist & Smart Auto-Priority Sort Bar */}
        <div className="luxury-card rounded-2xl p-4 flex flex-wrap items-center justify-between gap-3 text-xs">
          <div className="relative flex-1 min-w-[230px]">
            <Search className="w-4 h-4 text-zinc-500 absolute left-3.5 top-1/2 -translate-y-1/2" />
            <input
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Tìm theo tên dòng xe, thương hiệu (Aether, Valkyr, Aurelia, Corsa)..."
              className="w-full pl-10 pr-4 py-2.5 rounded-xl bg-zinc-950 border border-white/10 text-white focus:outline-none focus:border-[#D4AF37]"
            />
          </div>

          <div className="flex flex-wrap items-center gap-2.5">
            <button
              onClick={() => setOnlyReadyVin((v) => !v)}
              className={`px-3.5 py-2.5 rounded-xl border font-semibold transition cursor-pointer ${
                onlyReadyVin ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300' : 'bg-zinc-950 border-white/10 text-zinc-400 hover:text-white'
              }`}
            >
              Sẵn VIN giao ngay
            </button>

            <button
              onClick={() => setOnlyWishlist((v) => !v)}
              className={`px-3.5 py-2.5 rounded-xl border font-semibold flex items-center gap-1.5 transition cursor-pointer ${
                onlyWishlist ? 'bg-[#D4AF37]/20 border-[#D4AF37]/50 text-[#F3D9A4]' : 'bg-zinc-950 border-white/10 text-zinc-400 hover:text-white'
              }`}
            >
              <Heart className={`w-3.5 h-3.5 ${onlyWishlist ? 'fill-[#D4AF37] text-[#D4AF37]' : ''}`} /> Đã lưu ({wishlist.length})
            </button>

            <div className="flex items-center gap-2 px-3 py-1.5 rounded-xl bg-zinc-950 border border-white/10">
              <span className="text-zinc-500">Sắp xếp:</span>
              <select
                value={sortMode}
                onChange={(e) => setSortMode(e.target.value as SortMode)}
                className="bg-transparent text-white font-semibold focus:outline-none cursor-pointer"
              >
                <option value="ai_priority" className="bg-zinc-950">Đề xuất Tự động Thông minh (Auto-Priority)</option>
                <option value="price_asc" className="bg-zinc-950">Giá niêm yết: Thấp đến Cao</option>
                <option value="price_desc" className="bg-zinc-950">Giá niêm yết: Cao đến Thấp</option>
                <option value="hp_desc" className="bg-zinc-950">Công suất vận hành (HP)</option>
                <option value="range_desc" className="bg-zinc-950">Tầm hoạt động tối đa (km)</option>
              </select>
            </div>
          </div>
        </div>

        {/* Vehicle Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-7">
          {displayedModels.map((m, idx) => {
            const isSaved = wishlist.includes(m.modelId);
            const isTopAiPick = sortMode === 'ai_priority' && idx < 2;
            return (
              <div
                key={m.modelId}
                onClick={() => openConfigurator(m, 'order')}
                className="luxury-card rounded-3xl overflow-hidden flex flex-col justify-between group transition duration-300 cursor-pointer"
              >
                <div>
                  <div className="relative h-56 overflow-hidden bg-zinc-950">
                    <img src={m.imageUrl} alt={m.name} className="w-full h-full object-cover group-hover:scale-105 transition duration-700" />
                    <div className="absolute inset-0 bg-gradient-to-t from-[#101014] via-transparent to-black/25" />

                    <div className="absolute top-3.5 left-3.5 flex flex-wrap gap-1.5">
                      <span className={`px-2.5 py-1 rounded-full border text-[10px] font-bold tracking-wider backdrop-blur-md ${fuelBadge(m.fuelType)}`}>
                        {fuelLabel(m.fuelType)}
                      </span>
                      {isTopAiPick && (
                        <span className="px-2.5 py-1 rounded-full bg-[#D4AF37] text-zinc-950 text-[10px] font-extrabold tracking-wide">
                          Đề xuất Ưu tiên
                        </span>
                      )}
                    </div>

                    <button
                      type="button"
                      onClick={(e) => toggleWishlist(m.modelId, e)}
                      title="Lưu vào bộ sưu tập yêu thích"
                      className="absolute top-3.5 right-3.5 w-8 h-8 rounded-full bg-black/65 border border-white/15 flex items-center justify-center text-zinc-300 hover:text-white transition cursor-pointer"
                    >
                      <Heart className={`w-4 h-4 ${isSaved ? 'fill-[#D4AF37] text-[#D4AF37]' : ''}`} />
                    </button>

                    <div className="absolute bottom-3 left-4 right-4 flex items-center justify-between text-[11px]">
                      <span className="text-zinc-300 font-medium">{m.seats} chỗ • {m.drivetrain}</span>
                      <span className={`px-2.5 py-0.5 rounded-full font-semibold border ${
                        m.availableCount > 0 ? 'bg-black/75 border-emerald-500/35 text-emerald-300' : 'bg-black/75 border-white/10 text-zinc-400'
                      }`}>
                        {m.availableCount > 0 ? `Sẵn ${m.availableCount} VIN giao ngay` : 'Đặt hàng chế tác'}
                      </span>
                    </div>
                  </div>

                  <div className="p-6 space-y-4">
                    <div>
                      <div className="text-[10px] uppercase tracking-[0.22em] text-[#D4AF37] font-bold">
                        {m.brand.name} • {m.category.nameVi}
                      </div>
                      <h3 className="font-display text-xl font-extrabold text-white mt-1 group-hover:text-[#F3D9A4] transition">{m.name}</h3>
                      <p className="text-xs text-zinc-400 mt-1 line-clamp-2 leading-relaxed">{m.heroTagline}</p>
                    </div>

                    {/* Color Swatch Preview Dots */}
                    {m.trimOptions?.some((t: any) => t.optionType === 'Color' && t.colorHex) && (
                      <div className="flex items-center gap-2">
                        <span className="text-[10px] text-zinc-500 uppercase tracking-wider">Màu sơn:</span>
                        <div className="flex items-center gap-1.5">
                          {m.trimOptions.filter((t: any) => t.optionType === 'Color' && t.colorHex).map((c: any) => (
                            <span
                              key={c.trimOptionId}
                              title={c.optionName}
                              className="w-3.5 h-3.5 rounded-full border border-white/35 shadow-sm"
                              style={{ backgroundColor: c.colorHex }}
                            />
                          ))}
                        </div>
                      </div>
                    )}

                    <div className="grid grid-cols-3 gap-2 pt-1">
                      <div className="p-2.5 rounded-xl bg-zinc-950/90 border border-white/[0.06] text-center">
                        <div className="text-[10px] text-zinc-500">Công suất</div>
                        <div className="text-xs font-extrabold text-white mt-0.5">{m.horsepower} HP</div>
                      </div>
                      <div className="p-2.5 rounded-xl bg-zinc-950/90 border border-white/[0.06] text-center">
                        <div className="text-[10px] text-zinc-500">0–100 km/h</div>
                        <div className="text-xs font-extrabold text-[#E5C78E] mt-0.5">{m.zeroToHundredSec}s</div>
                      </div>
                      <div className="p-2.5 rounded-xl bg-zinc-950/90 border border-white/[0.06] text-center">
                        <div className="text-[10px] text-zinc-500">Tầm hoạt động</div>
                        <div className="text-xs font-extrabold text-emerald-400 mt-0.5">{m.rangeKm} km</div>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="px-6 pb-6 pt-3 flex items-center justify-between gap-3 border-t border-white/[0.06]">
                  <div>
                    <div className="text-[10px] text-zinc-500 uppercase tracking-wider">Giá niêm yết tiêu chuẩn</div>
                    <div className="font-display text-xl font-extrabold text-[#F3D9A4]">{formatBillion(m.basePrice)}</div>
                  </div>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={(e) => { e.stopPropagation(); openConfigurator(m, 'testdrive'); }}
                      className="px-3 py-2.5 rounded-xl bg-white/[0.05] hover:bg-white/[0.12] border border-white/10 text-zinc-200 text-xs font-semibold transition cursor-pointer"
                    >
                      Lái thử
                    </button>
                    <button
                      type="button"
                      onClick={(e) => { e.stopPropagation(); openConfigurator(m, 'order'); }}
                      className="px-4 py-2.5 rounded-xl bg-white text-zinc-950 hover:bg-[#E5C78E] text-xs font-extrabold flex items-center gap-1.5 transition cursor-pointer"
                    >
                      <SlidersHorizontal className="w-3.5 h-3.5" /> Cấu hình
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* 4. 3-CAR COMPARISON MATRIX & BANK INSTALLMENT SIMULATOR */}
      <div id="comparison-matrix">
        <CompareAndFinanceSection models={models} onOpenConfig={(m) => openConfigurator(m, 'order')} />
      </div>

      {/* 5. 5-YEAR TCO ANALYTICS (EV VS HYBRID VS PETROL) */}
      <section id="tco-analytics" className="max-w-7xl mx-auto px-6">
        <div className="luxury-card rounded-3xl p-6 lg:p-9 space-y-6">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <div>
              <div className="text-[11px] uppercase tracking-[0.24em] text-emerald-400 font-bold flex items-center gap-1.5">
                <Scale className="w-3.5 h-3.5" /> Total Cost of Ownership (5-Year Horizon)
              </div>
              <h2 className="font-display text-2xl lg:text-3xl font-extrabold text-white mt-1">Phân tích Chi phí Sở hữu 5 Năm (Thuần Điện vs Xe Xăng)</h2>
            </div>

            <div className="flex flex-wrap items-center gap-3 text-xs">
              <select value={tcoA} onChange={(e) => setTcoA(Number(e.target.value))} className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-emerald-500/40 text-white font-semibold">
                {models.map((m) => <option key={m.modelId} value={m.modelId}>Mẫu A: {m.name} ({m.fuelType})</option>)}
              </select>
              <span className="text-zinc-500 font-bold">ĐỐI CHIẾU</span>
              <select value={tcoB} onChange={(e) => setTcoB(Number(e.target.value))} className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-[#D4AF37]/40 text-white font-semibold">
                {models.map((m) => <option key={m.modelId} value={m.modelId}>Mẫu B: {m.name} ({m.fuelType})</option>)}
              </select>
              <div className="flex items-center gap-2 px-3.5 py-2 rounded-xl bg-zinc-950 border border-white/10">
                <span className="text-zinc-400"> Vận hành/năm:</span>
                <strong className="text-[#E5C78E]">{(annualKm / 1000).toFixed(0)}.000 km</strong>
                <input type="range" min={10000} max={40000} step={5000} value={annualKm} onChange={(e) => setAnnualKm(Number(e.target.value))} className="w-20 accent-[#D4AF37]" />
              </div>
            </div>
          </div>

          {tcoData && (
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
              <div className="lg:col-span-7 h-72">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={tcoData.comparison} layout="vertical" margin={{ left: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#27272A" />
                    <XAxis type="number" stroke="#a1a1aa" fontSize={11} tickFormatter={(v) => `${(v / 1e9).toFixed(1)} Tỷ`} />
                    <YAxis type="category" dataKey="name" stroke="#f4f4f5" fontSize={11} width={160} />
                    <Tooltip contentStyle={{ backgroundColor: '#111114', border: '1px solid #3f3f46', borderRadius: 12, fontSize: 12 }} formatter={(v: any) => formatVnd(Number(v))} />
                    <Legend wrapperStyle={{ fontSize: 11 }} />
                    <Bar dataKey="basePrice" stackId="a" name="Giá niêm yết" fill="#D4AF37" />
                    <Bar dataKey="registrationTax" stackId="a" name="Lệ phí trước bạ" fill="#f43f5e" />
                    <Bar dataKey="energyCost" stackId="a" name="Điện / Nhiên liệu 5 năm" fill="#10b981" />
                    <Bar dataKey="maintenanceCost" stackId="a" name="Bảo dưỡng định kỳ 5 năm" fill="#6366f1" />
                  </BarChart>
                </ResponsiveContainer>
              </div>

              <div className="lg:col-span-5 grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                {tcoData.comparison.map((c: any) => (
                  <div key={c.modelId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 space-y-2 text-xs">
                    <span className={`px-2 py-0.5 rounded-full border text-[10px] font-bold ${fuelBadge(c.fuelType)}`}>{c.fuelType}</span>
                    <div className="font-display font-bold text-white text-sm">{c.name}</div>
                    <div className="space-y-1.5 text-zinc-400">
                      <div className="flex justify-between"><span>Lệ phí trước bạ:</span><strong className="text-white">{formatBillion(c.registrationTax)}</strong></div>
                      <div className="flex justify-between"><span>Năng lượng 5 năm:</span><strong className="text-emerald-400">{formatBillion(c.energyCost)}</strong></div>
                      <div className="flex justify-between"><span>Bảo dưỡng 5 năm:</span><strong className="text-indigo-300">{formatBillion(c.maintenanceCost)}</strong></div>
                      <div className="flex justify-between"><span>Chi phí vận hành:</span><strong className="text-[#E5C78E]">{formatVnd(c.runningCostPerKm)}/km</strong></div>
                    </div>
                    <div className="pt-2.5 border-t border-white/10 flex justify-between text-sm font-extrabold text-white">
                      <span>Tổng TCO 5 năm:</span>
                      <span className="text-[#F3D9A4]">{formatBillion(c.totalTco)}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>

      {/* 6. PRIVATE CONCIERGE & TEST-DRIVE LOUNGE (AUTO-PRIORITY DISPATCH) */}
      <section id="private-concierge" className="max-w-7xl mx-auto px-6">
        <div className="luxury-card rounded-3xl p-7 lg:p-10 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center border-[#D4AF37]/25">
          <div className="lg:col-span-5 space-y-4">
            <div className="text-[11px] uppercase tracking-[0.26em] text-[#D4AF37] font-bold">Private Atelier Appointment</div>
            <h2 className="font-display text-3xl font-extrabold text-white leading-tight">
              Đặt lịch Lái thử Riêng tư &amp; Tư vấn Tài chính 1:1
            </h2>
            <p className="text-xs sm:text-sm text-zinc-400 leading-relaxed">
              Không yêu cầu tạo tài khoản trước. Ngay khi quý khách gửi yêu cầu, <strong>Hệ thống Auto-Priority</strong> tự động đánh giá hồ sơ, cam kết thời gian phản hồi SLA (tối đa 15 phút với dòng xe Flagship) và chỉ định Cố vấn chuyên trách kèm Thẻ QR đón tiếp tại sảnh.
            </p>
            <div className="space-y-2.5 pt-1 text-xs text-zinc-300">
              <div className="flex items-center gap-2.5"><Check className="w-4 h-4 text-[#D4AF37]" /> Chuẩn bị sẵn mẫu xe &amp; màu sơn theo yêu cầu trước giờ hẹn</div>
              <div className="flex items-center gap-2.5"><Check className="w-4 h-4 text-[#D4AF37]" /> Cấp ngay Thẻ QR Digital Pass check-in ưu tiên tại Showroom 5S</div>
              <div className="flex items-center gap-2.5"><Check className="w-4 h-4 text-[#D4AF37]" /> Thẩm định Thu cũ Đổi mới &amp; phê duyệt hạn mức trả góp tại chỗ</div>
            </div>
          </div>

          <div className="lg:col-span-7">
            <form onSubmit={submitConciergeLounge} className="p-6 rounded-2xl bg-zinc-950/90 border border-white/10 space-y-4 text-xs">
              <div className="grid grid-cols-2 gap-2 p-1 rounded-xl bg-zinc-900 border border-white/10">
                <button
                  type="button"
                  onClick={() => setConciergeType('TestDrive')}
                  className={`py-2.5 rounded-lg font-bold transition cursor-pointer ${conciergeType === 'TestDrive' ? 'gold-gradient text-zinc-950' : 'text-zinc-400 hover:text-white'}`}
                >
                  Đặt lịch Lái thử Riêng tư (Cấp QR Pass)
                </button>
                <button
                  type="button"
                  onClick={() => setConciergeType('Consultation')}
                  className={`py-2.5 rounded-lg font-bold transition cursor-pointer ${conciergeType === 'Consultation' ? 'bg-white text-zinc-950' : 'text-zinc-400 hover:text-white'}`}
                >
                  Nhận Báo giá Lăn bánh &amp; Tư vấn 1:1
                </button>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <div>
                  <label className="text-zinc-400 block mb-1">Danh xưng &amp; Họ tên *</label>
                  <input required value={conciergeName} onChange={(e) => setConciergeName(e.target.value)} placeholder="Anh/Chị Nguyễn Hoàng" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white focus:outline-none focus:border-[#D4AF37]" />
                </div>
                <div>
                  <label className="text-zinc-400 block mb-1">Số điện thoại liên hệ *</label>
                  <input required value={conciergePhone} onChange={(e) => setConciergePhone(e.target.value)} placeholder="0909 xxx xxx" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white focus:outline-none focus:border-[#D4AF37]" />
                </div>
                <div>
                  <label className="text-zinc-400 block mb-1">Email nhận Báo giá PDF</label>
                  <input type="email" value={conciergeEmail} onChange={(e) => setConciergeEmail(e.target.value)} placeholder="email@domain.vn" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white focus:outline-none focus:border-[#D4AF37]" />
                </div>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <div>
                  <label className="text-zinc-400 block mb-1">Mẫu xe quan tâm</label>
                  <select value={conciergeModelId} onChange={(e) => setConciergeModelId(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white">
                    {models.map((m) => <option key={m.modelId} value={m.modelId}>{m.name} ({formatBillion(m.basePrice)})</option>)}
                  </select>
                </div>
                <div>
                  <label className="text-zinc-400 block mb-1">Địa điểm Flagship 5S</label>
                  <select value={conciergeShowroomId} onChange={(e) => setConciergeShowroomId(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white">
                    {meta.showrooms?.map((s: any) => <option key={s.showroomId} value={s.showroomId}>{s.name}</option>)}
                  </select>
                </div>
                <div>
                  <label className="text-zinc-400 block mb-1">Khung giờ mong muốn</label>
                  <input type="datetime-local" value={tdDate} onChange={(e) => setTdDate(e.target.value)} className="w-full px-3 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white" />
                </div>
              </div>

              <div>
                <label className="text-zinc-400 block mb-1">Yêu cầu đặc biệt (Màu xe muốn xem, nhu cầu thu cũ đổi mới, phương án trả góp...)</label>
                <input value={conciergeNotes} onChange={(e) => setConciergeNotes(e.target.value)} placeholder="VD: Muốn trải nghiệm thực tế khả năng cách âm & nhận bảng tính trả góp 60 tháng" className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-900 border border-white/10 text-white focus:outline-none focus:border-[#D4AF37]" />
              </div>

              <button type="submit" disabled={conciergeSubmitting} className="w-full py-3.5 rounded-xl gold-gradient text-zinc-950 font-extrabold uppercase tracking-wider text-xs flex items-center justify-center gap-2 cursor-pointer hover:brightness-105">
                <PhoneCall className="w-4 h-4" />
                {conciergeSubmitting ? 'Hệ thống Auto-Priority đang điều phối Cố vấn...' : 'Xác nhận Đặt lịch & Kích hoạt Ưu tiên Tự động'}
              </button>

              {conciergeResult && (
                <div className={`p-4 rounded-2xl border ${conciergeResult.error ? 'bg-rose-500/15 border-rose-500/40 text-rose-200' : 'bg-emerald-500/12 border-emerald-500/35 text-emerald-100'}`}>
                  {conciergeResult.error ? (
                    <div>{conciergeResult.error}</div>
                  ) : (
                    <div className="flex flex-wrap items-center justify-between gap-4">
                      <div className="space-y-1">
                        <div className="flex items-center gap-2">
                          <span className="px-2.5 py-0.5 rounded-full bg-[#D4AF37] text-zinc-950 font-extrabold text-[10px]">
                            AUTO-PRIORITY: {conciergeResult.priorityTier} ({conciergeResult.priorityScore}/100)
                          </span>
                          <span className="text-[11px] text-emerald-300 font-semibold">Cam kết phản hồi SLA: {conciergeResult.slaMinutes} phút</span>
                        </div>
                        <div className="font-bold text-white text-sm">{conciergeResult.message}</div>
                        <div className="text-[11px] text-zinc-300">
                          Mã hồ sơ: <strong className="font-mono text-[#E5C78E]">{conciergeResult.bookingCode || conciergeResult.leadCode}</strong> • Cố vấn phụ trách: <strong>{conciergeResult.assignedAdvisor}</strong>
                        </div>
                      </div>
                      {conciergeResult.qrCodeToken && (
                        <div className="bg-white p-2 rounded-xl text-center shrink-0">
                          <QRCodeSVG value={conciergeResult.qrCodeToken} size={74} />
                          <div className="text-[9px] font-mono font-bold text-zinc-900 mt-1">{conciergeResult.qrCodeToken}</div>
                        </div>
                      )}
                    </div>
                  )}
                </div>
              )}
            </form>
          </div>
        </div>
      </section>

      {/* 7. EV SUPERCHARGER NETWORK & FLAGSHIP 5S SHOWROOMS */}
      <section id="flagship-network" className="max-w-7xl mx-auto px-6 grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-7 luxury-card rounded-3xl p-6 lg:p-7 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="font-display text-lg font-extrabold text-white flex items-center gap-2">
              <BatteryCharging className="w-5 h-5 text-emerald-400" /> Trạng thái Trạm Sạc Siêu nhanh 350kW (Thời gian thực)
            </h3>
            <span className="text-[11px] text-zinc-400">Chuẩn CCS2 DC 800V</span>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {chargers.map((ch) => (
              <div key={ch.stationId} className="p-4 rounded-2xl bg-zinc-950 border border-white/10 flex justify-between items-center text-xs">
                <div>
                  <div className="font-bold text-white">{ch.name}</div>
                  <div className="text-zinc-400 mt-0.5">{ch.city} • {ch.connectorType} • {formatVnd(ch.pricePerKwh)}/kWh</div>
                </div>
                <span className={`px-2.5 py-1 rounded-full text-[10px] font-bold ${
                  ch.status === 'Available' ? 'bg-emerald-500/20 text-emerald-300' : ch.status === 'Charging' ? 'bg-amber-500/20 text-amber-300' : 'bg-zinc-800 text-zinc-400'
                }`}>
                  {ch.status === 'Available' ? 'Sẵn sàng' : ch.status === 'Charging' ? 'Đang sạc' : 'Bảo trì'}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-5 luxury-card rounded-3xl p-6 lg:p-7 space-y-3.5">
          <h3 className="font-display text-lg font-extrabold text-white flex items-center gap-2">
            <MapPin className="w-5 h-5 text-[#D4AF37]" /> Hệ thống Showroom &amp; Xưởng Dịch vụ 5S
          </h3>
          {meta.showrooms?.map((s: any) => (
            <div key={s.showroomId} className="p-3.5 rounded-2xl bg-zinc-950 border border-white/10 text-xs space-y-1">
              <div className="font-bold text-[#F3D9A4] flex items-center justify-between">
                <span>{s.name}</span>
                <span className="text-[10px] text-zinc-400">{s.city}</span>
              </div>
              <div className="text-zinc-400">{s.address}</div>
              <div className="text-zinc-500">Đường dây nóng: <strong className="text-white">{s.hotline}</strong></div>
            </div>
          ))}
        </div>
      </section>

      {/* 8. BESPOKE ATELIER CONFIGURATOR + REGIONAL ON-ROAD CALCULATOR + QUOTATION PRINT MODAL */}
      {activeModel && (
        <div className="fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-4 overflow-y-auto no-print">
          <div className="bg-[#0E0E12] border border-[#D4AF37]/35 rounded-3xl max-w-5xl w-full overflow-hidden shadow-2xl grid grid-cols-1 lg:grid-cols-12 my-auto">
            {/* Left Studio Visualizer */}
            <div className="lg:col-span-6 bg-zinc-950 p-6 lg:p-7 flex flex-col justify-between border-b lg:border-b-0 lg:border-r border-white/10">
              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <span className={`px-3 py-1 rounded-full border text-[10px] font-bold ${fuelBadge(activeModel.fuelType)}`}>
                    {fuelLabel(activeModel.fuelType)}
                  </span>
                  <span className="text-xs font-mono text-zinc-400">{activeModel.brand.name} • {activeModel.modelCode}</span>
                </div>

                <div className="relative rounded-2xl overflow-hidden border border-white/10">
                  <img src={activeModel.imageUrl} alt={activeModel.name} className="w-full h-56 object-cover" />
                  {selectedOptions.Color?.colorHex && (
                    <div
                      className="absolute inset-0 mix-blend-Soft-Light opacity-25 pointer-events-none"
                      style={{ background: `linear-gradient(135deg, ${selectedOptions.Color.colorHex}, transparent 70%)` }}
                    />
                  )}
                  {selectedOptions.Color && (
                    <div className="absolute bottom-2.5 left-3 px-2.5 py-1 rounded-lg bg-black/75 backdrop-blur text-[10px] text-white flex items-center gap-1.5 border border-white/10">
                      <span className="w-2.5 h-2.5 rounded-full border border-white/50" style={{ backgroundColor: selectedOptions.Color.colorHex }} />
                      Ngoại thất: <strong>{selectedOptions.Color.optionName}</strong>
                    </div>
                  )}
                </div>

                <div>
                  <h3 className="font-display text-2xl font-extrabold text-white">{activeModel.name}</h3>
                  <p className="text-xs text-zinc-400 mt-1 leading-relaxed">{activeModel.description}</p>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center text-xs">
                  <div className="p-2.5 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">Công suất</div><strong className="text-white">{activeModel.horsepower} HP</strong></div>
                  <div className="p-2.5 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">0–100 km/h</div><strong className="text-[#E5C78E]">{activeModel.zeroToHundredSec}s</strong></div>
                  <div className="p-2.5 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">Cấu hình</div><strong className="text-white">{activeModel.seats} chỗ</strong></div>
                  <div className="p-2.5 rounded-xl bg-zinc-900 border border-white/5"><div className="text-[10px] text-zinc-500">Bảo hành</div><strong className="text-emerald-400">{activeModel.warrantyYears} năm</strong></div>
                </div>
              </div>

              {/* Categorized Bespoke Trim Options */}
              <div className="pt-5 space-y-2.5">
                <div className="text-xs font-bold text-zinc-300">Cá nhân hóa Màu sơn, Nội thất Da Nappa &amp; Gói Công nghệ:</div>
                <div className="flex flex-wrap gap-2">
                  {activeModel.trimOptions?.map((opt: any) => {
                    const isPicked = selectedOptions[opt.optionType]?.trimOptionId === opt.trimOptionId;
                    return (
                      <button
                        key={opt.trimOptionId}
                        onClick={() => setSelectedOptions((prev) => ({ ...prev, [opt.optionType]: isPicked ? undefined : opt }))}
                        className={`px-3 py-1.5 rounded-xl border text-[11px] flex items-center gap-2 transition cursor-pointer ${
                          isPicked ? 'border-[#D4AF37] bg-[#D4AF37]/15 text-white font-bold' : 'border-white/10 bg-zinc-900 text-zinc-300 hover:border-white/25'
                        }`}
                      >
                        {opt.colorHex && <span className="w-3 h-3 rounded-full border border-white/40" style={{ backgroundColor: opt.colorHex }} />}
                        <span>{opt.optionName}</span>
                        {opt.priceDelta > 0 && <span className="text-[#E5C78E]">+{formatBillion(opt.priceDelta)}</span>}
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>

            {/* Right On-Road Pricing, VIN Reservation & Test-Drive Panel */}
            <div className="lg:col-span-6 p-6 lg:p-7 flex flex-col justify-between space-y-4 relative">
              <button onClick={() => setActiveModel(null)} className="absolute top-4 right-4 p-1.5 rounded-xl text-zinc-400 hover:text-white hover:bg-white/10 cursor-pointer">
                <X className="w-5 h-5" />
              </button>

              <div className="space-y-3.5">
                <div className="flex bg-zinc-950 p-1 rounded-2xl border border-white/10 mr-8">
                  <button onClick={() => { setActionTab('order'); setModalFeedback(null); }} className={`flex-1 py-2.5 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer ${actionTab === 'order' ? 'gold-gradient text-zinc-950' : 'text-zinc-400'}`}>
                    <CreditCard className="w-3.5 h-3.5" /> Báo giá Lăn bánh &amp; Giữ VIN
                  </button>
                  <button onClick={() => { setActionTab('testdrive'); setModalFeedback(null); }} className={`flex-1 py-2.5 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer ${actionTab === 'testdrive' ? 'bg-white text-zinc-950' : 'text-zinc-400'}`}>
                    <Calendar className="w-3.5 h-3.5" /> Đặt lịch Lái thử Riêng
                  </button>
                </div>

                {actionTab === 'order' ? (
                  <div className="space-y-3 text-xs">
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                      <div>
                        <label className="text-zinc-400 block mb-1">Số khung VIN sẵn kho (Auto-FIFO):</label>
                        <select value={selectedVinId} onChange={(e) => setSelectedVinId(Number(e.target.value))} className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/12 text-white">
                          {activeModel.availableVins?.length === 0 ? (
                            <option value={0}>Đặt chế tác từ nhà máy (4–6 tuần)</option>
                          ) : (
                            activeModel.availableVins.map((v: any, idx: number) => (
                              <option key={v.inventoryId} value={v.inventoryId}>
                                {idx === 0 ? '[Ưu tiên #1] ' : ''}{v.vinNumber} • {v.exteriorColor} ({v.showroomCity})
                              </option>
                            ))
                          )}
                        </select>
                      </div>
                      <div>
                        <label className="text-zinc-400 block mb-1">Nơi đăng ký biển số:</label>
                        <select value={region} onChange={(e) => setRegion(e.target.value as RegionKey)} className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/12 text-white">
                          <option value="HCM">TP. Hồ Chí Minh</option>
                          <option value="HN">Hà Nội</option>
                          <option value="PROVINCE">Đà Nẵng &amp; Tỉnh thành khác</option>
                        </select>
                      </div>
                    </div>

                    <div className="grid grid-cols-2 gap-2">
                      <button onClick={() => setPaymentType('Installment')} className={`py-2 rounded-xl border font-bold cursor-pointer ${paymentType === 'Installment' ? 'border-[#D4AF37] bg-[#D4AF37]/15 text-[#F3D9A4]' : 'border-white/10 text-zinc-400'}`}>Tài chính Ngân hàng (8.5%)</button>
                      <button onClick={() => setPaymentType('Full')} className={`py-2 rounded-xl border font-bold cursor-pointer ${paymentType === 'Full' ? 'border-[#D4AF37] bg-[#D4AF37]/15 text-[#F3D9A4]' : 'border-white/10 text-zinc-400'}`}>Thanh toán Trả thẳng</button>
                    </div>

                    {paymentType === 'Installment' && (
                      <div className="grid grid-cols-2 gap-2 p-3 rounded-2xl bg-zinc-950 border border-white/10">
                        <div>
                          <label className="text-[11px] text-zinc-400">Vốn tự có trả trước ({downPct}%)</label>
                          <input type="range" min={20} max={70} step={5} value={downPct} onChange={(e) => setDownPct(Number(e.target.value))} className="w-full accent-[#D4AF37]" />
                        </div>
                        <div>
                          <label className="text-[11px] text-zinc-400">Thời hạn tài trợ</label>
                          <select value={loanMonths} onChange={(e) => setLoanMonths(Number(e.target.value))} className="w-full mt-0.5 px-2 py-1 rounded-lg bg-zinc-900 border border-white/10 text-white">
                            {[36, 48, 60, 84].map((m) => <option key={m} value={m}>{m} tháng ({m / 12} năm)</option>)}
                          </select>
                        </div>
                        <div className="col-span-2 flex justify-between pt-1 border-t border-white/10">
                          <span className="text-zinc-400">Thanh toán gốc &amp; lãi dự kiến:</span>
                          <strong className="text-emerald-400 text-sm">{formatVnd(estLoanMonthly)}/tháng</strong>
                        </div>
                      </div>
                    )}

                    <div>
                      <label className="text-zinc-400 block mb-1">Mã Đặc quyền Ưu đãi (EVGREEN50, HYBRIDVIP3, AUTOVERSE20):</label>
                      <input value={promoCode} onChange={(e) => setPromoCode(e.target.value.toUpperCase())} className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/10 text-white uppercase font-mono" />
                    </div>

                    <div className="p-4 rounded-2xl bg-zinc-950 border border-[#D4AF37]/30 space-y-1.5">
                      <div className="flex justify-between text-zinc-400"><span>Giá xe + Tùy chọn Bespoke:</span><span className="text-white">{formatVnd(baseSelling + optionsTotal)}</span></div>
                      {promoDiscount > 0 && (
                        <div className="flex justify-between text-emerald-400"><span>Đặc quyền ưu đãi ({promoCode}):</span><strong>-{formatVnd(promoDiscount)}</strong></div>
                      )}
                      <div className="flex justify-between text-zinc-400">
                        <span>Lệ phí trước bạ ({activeModel.fuelType === 'EV' ? '0% NĐ 51/2025' : `${Math.round(regCfg.iceTaxRate * 100)}%`}):</span>
                        <span className={activeModel.fuelType === 'EV' ? 'text-emerald-400 font-bold' : 'text-white'}>{formatVnd(regTax)}</span>
                      </div>
                      <div className="flex justify-between text-zinc-400">
                        <span>Biển số ({regCfg.label}) + Đăng kiểm:</span>
                        <span className="text-white">{formatVnd(regCfg.plateFee + regCfg.inspectionAndIns)}</span>
                      </div>
                      <div className="flex justify-between text-base font-extrabold text-white pt-2 border-t border-white/10">
                        <span>Tổng chi phí lăn bánh:</span><span className="text-[#F3D9A4]">{formatVnd(estTotal)}</span>
                      </div>
                      <div className="flex justify-between text-[11px] text-emerald-400">
                        <span>Khoản đặt cọc khóa số khung VIN (5%):</span><strong>{formatVnd(Math.round(estTotal * 0.05))}</strong>
                      </div>
                    </div>

                    <div className="grid grid-cols-1 sm:grid-cols-12 gap-2">
                      <button
                        type="button"
                        onClick={() => setQuotationPrintOpen(true)}
                        className="sm:col-span-5 py-3 rounded-xl bg-white/[0.06] hover:bg-white/[0.12] border border-white/15 text-white font-bold text-xs flex items-center justify-center gap-1.5 cursor-pointer"
                      >
                        <Printer className="w-3.5 h-3.5 text-[#D4AF37]" /> Phiếu Báo Giá A4
                      </button>
                      <button
                        type="button"
                        onClick={handleDepositOrder}
                        className="sm:col-span-7 py-3 rounded-xl gold-gradient text-zinc-950 font-extrabold text-xs flex items-center justify-center gap-1.5 cursor-pointer hover:brightness-105"
                      >
                        <ShieldCheck className="w-4 h-4" /> {user ? 'Đặt cọc & Khóa số VIN ngay' : 'Đăng nhập để Đặt cọc giữ VIN'}
                      </button>
                    </div>
                  </div>
                ) : (
                  <div className="space-y-3 text-xs">
                    {!user && (
                      <div className="grid grid-cols-2 gap-2.5">
                        <div>
                          <label className="text-zinc-400 block mb-1">Họ và tên Quý khách *</label>
                          <input value={guestName} onChange={(e) => setGuestName(e.target.value)} placeholder="Nguyễn Minh Hoàng" className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/12 text-white" />
                        </div>
                        <div>
                          <label className="text-zinc-400 block mb-1">Số điện thoại di động *</label>
                          <input value={guestPhone} onChange={(e) => setGuestPhone(e.target.value)} placeholder="0909 xxx xxx" className="w-full px-3 py-2 rounded-xl bg-zinc-950 border border-white/12 text-white" />
                        </div>
                      </div>
                    )}
                    <div>
                      <label className="text-zinc-400 block mb-1">Chọn Showroom Flagship đón tiếp:</label>
                      <select value={tdShowroomId} onChange={(e) => setTdShowroomId(Number(e.target.value))} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white">
                        {meta.showrooms?.map((s: any) => <option key={s.showroomId} value={s.showroomId}>{s.name} ({s.city})</option>)}
                      </select>
                    </div>
                    <div>
                      <label className="text-zinc-400 block mb-1">Thời gian trải nghiệm mong muốn:</label>
                      <input type="datetime-local" value={tdDate} onChange={(e) => setTdDate(e.target.value)} className="w-full px-3 py-2.5 rounded-xl bg-zinc-950 border border-white/12 text-white" />
                    </div>
                    <button onClick={handleModalTestDrive} className="w-full py-3.5 rounded-xl gold-gradient text-zinc-950 font-extrabold text-xs flex items-center justify-center gap-2 cursor-pointer">
                      <Gauge className="w-4 h-4" /> Xác nhận Lịch Lái thử Riêng &amp; Nhận Thẻ QR VIP
                    </button>
                  </div>
                )}

                {modalFeedback && (
                  <div className={`p-3.5 rounded-2xl border text-xs space-y-2 ${modalFeedback.ok ? 'bg-emerald-500/12 border-emerald-500/35 text-emerald-100' : 'bg-rose-500/15 border-rose-500/40 text-rose-200'}`}>
                    <div className="font-bold flex items-center gap-1.5"><Check className="w-4 h-4 shrink-0" /> <span>{modalFeedback.msg}</span></div>
                    {modalFeedback.qr && (
                      <div className="flex items-center gap-3 pt-1">
                        <div className="bg-white p-2 rounded-xl shrink-0"><QRCodeSVG value={modalFeedback.qr} size={80} /></div>
                        <div className="text-[11px] text-zinc-300 space-y-0.5">
                          <div className="font-mono font-bold text-[#E5C78E] flex items-center gap-1"><QrCode className="w-3.5 h-3.5" /> {modalFeedback.qr}</div>
                          {modalFeedback.tier && <div>Mức ưu tiên tự động: <strong>{modalFeedback.tier}</strong></div>}
                          <div>Xuất trình mã QR tại sảnh Flagship để Cố vấn đón tiếp ngay.</div>
                        </div>
                      </div>
                    )}
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* 9. OFFICIAL PRINTABLE A4 PERSONALIZED QUOTATION SHEET */}
      {quotationPrintOpen && activeModel && (
        <div className="fixed inset-0 z-[60] bg-black/90 flex items-center justify-center p-4 overflow-y-auto">
          <div className="bg-white text-zinc-900 rounded-2xl max-w-2xl w-full p-8 space-y-5 shadow-2xl my-auto">
            <div className="flex items-start justify-between border-b-2 border-zinc-900 pb-4">
              <div>
                <div className="font-display text-xl font-extrabold tracking-widest">AUTOVERSE ATELIER VIETNAM</div>
                <div className="text-xs text-zinc-600 mt-0.5">Flagship Quận 1: 88 Đồng Khởi, TP.HCM • Hotline: 1900 888 001</div>
              </div>
              <div className="text-right text-xs">
                <div className="font-bold uppercase">PHIẾU BÁO GIÁ LĂN BÁNH CHÍNH THỨC</div>
                <div className="text-zinc-500">Ngày hiệu lực: {new Date().toLocaleDateString('vi-VN')}</div>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-4 text-xs bg-zinc-50 p-4 rounded-xl border border-zinc-200">
              <div>
                <div className="text-zinc-500 uppercase font-bold text-[10px]">Dòng xe Cấu hình</div>
                <div className="font-bold text-sm mt-0.5">{activeModel.name}</div>
                <div>Hệ truyền động: {activeModel.fuelType} • {activeModel.horsepower} HP • {activeModel.drivetrain}</div>
                <div>Số khung VIN đề xuất: <strong className="font-mono">{activeVin?.vinNumber || 'Đặt chế tác mới'}</strong></div>
              </div>
              <div>
                <div className="text-zinc-500 uppercase font-bold text-[10px]">Kính gửi Quý khách hàng</div>
                <div className="font-bold text-sm mt-0.5">{user?.fullName || guestName || 'Quý khách hàng VIP'}</div>
                <div>Khu vực đăng ký: <strong>{regCfg.label}</strong></div>
                <div>Chế độ bảo hành: <strong>{activeModel.warrantyYears} năm chính hãng</strong></div>
              </div>
            </div>

            <table className="w-full text-xs border border-zinc-300">
              <thead className="bg-zinc-100 border-b border-zinc-300">
                <tr><th className="p-2.5 text-left">Hạng mục Chi phí</th><th className="p-2.5 text-right">Thành tiền (VNĐ)</th></tr>
              </thead>
              <tbody className="divide-y divide-zinc-200">
                <tr><td className="p-2.5">Giá xe tiêu chuẩn ({activeModel.modelCode})</td><td className="p-2.5 text-right font-semibold">{formatVnd(baseSelling)}</td></tr>
                <tr><td className="p-2.5">Tùy chọn cá nhân hóa Bespoke ({Object.values(selectedOptions).filter(Boolean).map((o: any) => o.optionName).join(', ') || 'Tiêu chuẩn'})</td><td className="p-2.5 text-right">{formatVnd(optionsTotal)}</td></tr>
                {promoDiscount > 0 && (
                  <tr><td className="p-2.5 text-emerald-700 font-semibold">Chương trình ưu đãi ({promoCode})</td><td className="p-2.5 text-right text-emerald-700 font-bold">-{formatVnd(promoDiscount)}</td></tr>
                )}
                <tr><td className="p-2.5">Lệ phí trước bạ ({activeModel.fuelType === 'EV' ? '0% — Miễn theo Nghị định 51/2025/NĐ-CP' : `${Math.round(regCfg.iceTaxRate * 100)}%`})</td><td className="p-2.5 text-right">{formatVnd(regTax)}</td></tr>
                <tr><td className="p-2.5">Lệ phí cấp biển số ({regCfg.label}) &amp; Đăng kiểm, Bảo hiểm TNDS</td><td className="p-2.5 text-right">{formatVnd(regCfg.plateFee + regCfg.inspectionAndIns)}</td></tr>
                <tr className="bg-zinc-100 font-extrabold text-sm">
                  <td className="p-3">TỔNG CHI PHÍ LĂN BÁNH TRỌN GÓI DỰ KIẾN</td>
                  <td className="p-3 text-right">{formatVnd(estTotal)}</td>
                </tr>
              </tbody>
            </table>

            {paymentType === 'Installment' && (
              <div className="p-3.5 rounded-xl bg-zinc-50 border border-zinc-200 text-xs flex justify-between items-center">
                <span>Phương án Tài chính Trả góp ({loanMonths} tháng, trả trước {downPct}%, lãi suất ưu đãi 8.5%/năm):</span>
                <strong className="text-sm">{formatVnd(estLoanMonthly)} / tháng</strong>
              </div>
            )}

            <div className="flex justify-end gap-2 pt-2 no-print">
              <button onClick={() => window.print()} className="px-5 py-2.5 rounded-xl bg-zinc-900 text-white font-bold text-xs flex items-center gap-1.5 cursor-pointer">
                <Printer className="w-4 h-4" /> In / Lưu PDF Báo Giá
              </button>
              <button onClick={() => setQuotationPrintOpen(false)} className="px-4 py-2.5 rounded-xl bg-zinc-200 text-zinc-800 font-bold text-xs cursor-pointer">
                Đóng
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
