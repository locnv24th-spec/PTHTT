import * as signalR from '@microsoft/signalr';

const TOKEN_KEY = 'autoverse_jwt';
const USER_KEY = 'autoverse_user';

export interface Permission {
  featureCode: string;
  nameVi: string;
  nameEn: string;
  moduleGroup: string;
  canView: boolean;
  canEdit: boolean;
}

export interface AuthUser {
  token: string;
  accountType: 'employee' | 'customer';
  userId: number;
  code: string;
  fullName: string;
  email: string;
  roleName: string;
  vipTier?: string | null;
  loyaltyPoints: number;
  permissions: Permission[];
}

export function getToken(): string | null { return localStorage.getItem(TOKEN_KEY); }
export function getUser(): AuthUser | null {
  try { return JSON.parse(localStorage.getItem(USER_KEY) || 'null'); } catch { return null; }
}
export function saveSession(user: AuthUser) {
  localStorage.setItem(TOKEN_KEY, user.token);
  localStorage.setItem(USER_KEY, JSON.stringify(user));
}
export function clearSession() {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USER_KEY);
}

export async function apiFetch<T = any>(path: string, options: RequestInit = {}): Promise<T> {
  const token = getToken();
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(options.headers as Record<string, string> || {}),
  };
  if (token) headers['Authorization'] = `Bearer ${token}`;

  const res = await fetch(path, { ...options, headers });
  if (!res.ok) {
    let msg = `HTTP ${res.status}`;
    try { const e = await res.json(); msg = e.message || e.title || msg; } catch {}
    throw new Error(msg);
  }
  const ct = res.headers.get('content-type') || '';
  return ct.includes('application/json') ? (await res.json()) : ((await res.text()) as any);
}

export async function downloadAuthFile(path: string, filename: string) {
  const token = getToken();
  const res = await fetch(path, { headers: token ? { Authorization: `Bearer ${token}` } : {} });
  if (!res.ok) throw new Error('Không thể tải tệp.');
  const blob = await res.blob();
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = filename; document.body.appendChild(a); a.click(); a.remove();
  URL.revokeObjectURL(url);
}

export function createSyncHub() {
  return new signalR.HubConnectionBuilder()
    .withUrl('/hubs/autoverse')
    .withAutomaticReconnect()
    .configureLogging(signalR.LogLevel.Warning)
    .build();
}

export function formatVnd(v: number): string {
  return new Intl.NumberFormat('vi-VN').format(Math.round(v || 0)) + ' ₫';
}

export function formatBillion(v: number): string {
  if (v >= 1_000_000_000) return `${(v / 1_000_000_000).toFixed(2)} Tỷ`;
  if (v >= 1_000_000) return `${Math.round(v / 1_000_000)} Tr`;
  return formatVnd(v);
}
