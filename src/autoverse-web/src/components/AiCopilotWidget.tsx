import React, { useEffect, useState, useRef } from 'react';
import { Sparkles, Send, X, Bot, Zap, Fuel, ArrowUpRight, Smartphone } from 'lucide-react';
import { apiFetch, formatBillion, type AuthUser } from '../api';

interface ChatMsg {
  role: 'user' | 'ai';
  text: string;
  channel?: string;
  intent?: string;
  vehicles?: any[];
}

interface Props {
  user: AuthUser | null;
  open: boolean;
  setOpen: (v: boolean) => void;
  onSelectVehicleId: (modelId: number) => void;
}

const QUICK_PROMPTS = [
  'So sánh chi phí nuôi xe điện vs xe xăng 5 năm',
  'Tư vấn SUV 7 chỗ dưới 2 tỷ',
  'Tính trả góp xe Aether X9',
  'Khuyến mãi và ưu đãi trước bạ hôm nay',
  'Kiểm tra kho xe sẵn VIN giao ngay',
];

export const AiCopilotWidget: React.FC<Props> = ({ user, open, setOpen, onSelectVehicleId }) => {
  const [sessionId] = useState(() => localStorage.getItem('av_ai_sid') || (() => {
    const s = 'av-' + Math.random().toString(36).slice(2, 10);
    localStorage.setItem('av_ai_sid', s);
    return s;
  })());
  const [messages, setMessages] = useState<ChatMsg[]>([
    {
      role: 'ai',
      text: 'Kính chào quý khách đến với **AutoVerse AI Concierge**. Tôi sẵn sàng hỗ trợ quý khách lựa chọn dòng Xe Thuần Điện (EV), Hybrid Hạng Sang hoặc Xe Xăng Hiệu năng cao phù hợp nhất, đối chiếu chi phí sở hữu 5 năm (TCO), hoạch định trả góp và kiểm tra số khung VIN thực tế tại Showroom.',
    },
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    apiFetch<any[]>(`/api/aicopilot/history?sessionId=${sessionId}`)
      .then((hist) => {
        if (hist.length > 0) {
          const mapped: ChatMsg[] = [];
          hist.forEach((h) => {
            mapped.push({ role: 'user', text: h.userMessage, channel: h.channel });
            mapped.push({ role: 'ai', text: h.aiResponse, intent: h.detectedIntent, channel: h.channel });
          });
          setMessages(mapped);
        }
      })
      .catch(() => {});
  }, [open, sessionId, user?.userId]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, open]);

  const sendMessage = async (textOverride?: string) => {
    const msg = (textOverride ?? input).trim();
    if (!msg || loading) return;
    setInput('');
    setMessages((prev) => [...prev, { role: 'user', text: msg, channel: 'Web' }]);
    setLoading(true);
    try {
      const res = await apiFetch('/api/aicopilot/chat', {
        method: 'POST',
        body: JSON.stringify({
          sessionId,
          message: msg,
          channel: 'Web',
          customerId: user?.accountType === 'customer' ? user.userId : null,
        }),
      });
      setMessages((prev) => [
        ...prev,
        { role: 'ai', text: res.reply, intent: res.detectedIntent, vehicles: res.recommendedVehicles },
      ]);
    } catch (err: any) {
      setMessages((prev) => [...prev, { role: 'ai', text: `Lỗi kết nối AI Copilot: ${err.message}` }]);
    } finally {
      setLoading(false);
    }
  };

  const renderMarkdownText = (txt: string) =>
    txt.split('\n').map((line, i) => (
      <p key={i} className={line.trim() === '' ? 'h-2' : 'leading-relaxed'}>
        {line.split(/(\*\*.*?\*\*)/g).map((part, j) =>
          part.startsWith('**') && part.endsWith('**') ? (
            <strong key={j} className="text-[#F3D9A4] font-semibold">{part.slice(2, -2)}</strong>
          ) : (
            <span key={j}>{part}</span>
          )
        )}
      </p>
    ));

  if (!open) {
    return (
      <button
        onClick={() => setOpen(true)}
        className="fixed bottom-6 right-6 z-40 group flex items-center gap-3 px-5 py-3.5 rounded-full gold-gradient text-zinc-950 font-bold text-sm shadow-2xl shadow-[#D4A359]/30 hover:scale-105 transition cursor-pointer no-print"
      >
        <Sparkles className="w-5 h-5" />
        <span>AI Concierge</span>
        <span className="w-2 h-2 rounded-full bg-emerald-600 animate-ping" />
      </button>
    );
  }

  return (
    <div className="fixed bottom-5 right-5 z-50 w-[410px] max-w-[calc(100vw-24px)] h-[620px] max-h-[85vh] bg-[#111114] border border-[#E2C08D]/30 rounded-3xl shadow-2xl shadow-black/80 flex flex-col overflow-hidden no-print">
      {/* Header */}
      <div className="px-5 py-4 bg-gradient-to-r from-[#18181B] via-[#1E1B16] to-[#111114] border-b border-white/10 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-2xl gold-gradient flex items-center justify-center text-zinc-950">
            <Bot className="w-5 h-5" />
          </div>
          <div>
            <div className="font-display font-bold text-white text-sm flex items-center gap-1.5">
              AutoVerse AI Copilot
              <span className="px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-[9px] font-bold">LIVE DB</span>
            </div>
            <div className="text-[11px] text-zinc-400 flex items-center gap-1">
              <Smartphone className="w-3 h-3 text-[#E2C08D]" /> Đồng bộ lịch sử Web & Mobile App
            </div>
          </div>
        </div>
        <button onClick={() => setOpen(false)} className="p-1.5 rounded-xl text-zinc-400 hover:text-white hover:bg-white/10 cursor-pointer">
          <X className="w-4 h-4" />
        </button>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-3.5 text-xs">
        {messages.map((m, idx) => (
          <div key={idx} className={`flex flex-col ${m.role === 'user' ? 'items-end' : 'items-start'}`}>
            <div className={`max-w-[88%] rounded-2xl px-3.5 py-2.5 ${
              m.role === 'user'
                ? 'bg-[#E2C08D] text-zinc-950 font-medium rounded-br-sm'
                : 'bg-zinc-900 border border-white/10 text-zinc-200 rounded-bl-sm space-y-1'
            }`}>
              {m.channel === 'MobileApp' && (
                <div className="text-[9px] uppercase tracking-wider opacity-70 mb-1">📱 Đồng bộ từ Mobile App</div>
              )}
              {m.role === 'ai' ? renderMarkdownText(m.text) : m.text}
            </div>

            {m.vehicles && m.vehicles.length > 0 && (
              <div className="w-full mt-2 space-y-1.5">
                {m.vehicles.map((v) => (
                  <button
                    key={v.modelId}
                    onClick={() => { onSelectVehicleId(v.modelId); setOpen(false); }}
                    className="w-full p-2 rounded-xl bg-zinc-950 border border-white/10 hover:border-[#E2C08D]/60 flex items-center gap-2.5 text-left transition cursor-pointer"
                  >
                    <img src={v.imageUrl} alt={v.name} className="w-16 h-11 object-cover rounded-lg shrink-0" />
                    <div className="flex-1 min-w-0">
                      <div className="font-bold text-white truncate flex items-center gap-1">
                        {v.fuelType === 'EV' ? <Zap className="w-3 h-3 text-emerald-400" /> : <Fuel className="w-3 h-3 text-[#E2C08D]" />}
                        {v.name}
                      </div>
                      <div className="text-[10px] text-zinc-400">{formatBillion(v.basePrice)} • {v.horsepower} HP • Sẵn {v.availableCount} VIN</div>
                    </div>
                    <ArrowUpRight className="w-4 h-4 text-[#E2C08D] shrink-0" />
                  </button>
                ))}
              </div>
            )}
          </div>
        ))}
        {loading && <div className="text-zinc-400 italic text-[11px]">AutoVerse AI đang phân tích dữ liệu kho xe & TCO...</div>}
        <div ref={bottomRef} />
      </div>

      {/* Quick Prompts */}
      <div className="px-3 py-2 border-t border-white/5 flex gap-1.5 overflow-x-auto bg-zinc-950/60">
        {QUICK_PROMPTS.map((q) => (
          <button
            key={q}
            onClick={() => sendMessage(q)}
            className="shrink-0 px-2.5 py-1 rounded-full bg-zinc-900 border border-white/10 text-[10px] text-zinc-300 hover:border-[#E2C08D]/50 hover:text-white cursor-pointer"
          >
            {q}
          </button>
        ))}
      </div>

      {/* Input */}
      <form onSubmit={(e) => { e.preventDefault(); sendMessage(); }} className="p-3 bg-zinc-950 border-t border-white/10 flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Hỏi AI về xe xăng, xe điện, trả góp, TCO..."
          className="flex-1 px-3.5 py-2 rounded-xl bg-zinc-900 border border-white/10 text-xs text-white focus:outline-none focus:border-[#E2C08D]"
        />
        <button type="submit" disabled={loading} className="px-3.5 py-2 rounded-xl gold-gradient text-zinc-950 font-bold cursor-pointer disabled:opacity-50">
          <Send className="w-4 h-4" />
        </button>
      </form>
    </div>
  );
};
