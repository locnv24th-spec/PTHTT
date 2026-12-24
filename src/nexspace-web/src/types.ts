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
  accountType: 'staff' | 'member';
  userId: number;
  code: string;
  fullName: string;
  email: string;
  roleName: string;
  tierName?: string | null;
  points: number;
  creditHoursBalance: number;
  permissions: Permission[];
}

export interface FloorplanSpace {
  spaceId: number;
  spaceCode: string;
  name: string;
  branchId: number;
  spaceTypeId: number;
  spaceTypeCode: string;
  spaceTypeNameVi: string;
  spaceTypeNameEn: string;
  colorHex: string;
  floorLevel: number;
  capacity: number;
  hourlyRate: number;
  posX: number;
  posY: number;
  width: number;
  height: number;
  amenities?: string;
  baseStatus: string;
  liveStatus: 'Available' | 'Reserved' | 'Occupied' | 'Maintenance';
  currentBooking?: {
    bookingId: number;
    bookingCode: string;
    qrToken: string;
    memberName: string;
    startTime: string;
    endTime: string;
    status: string;
  } | null;
}

export interface PriceQuote {
  hours: number;
  multiplierApplied: number;
  pricingRuleName?: string | null;
  baseAmount: number;
  equipmentAmount: number;
  tierDiscountPercent: number;
  promoDiscountPercent: number;
  discountAmount: number;
  creditsUsed: number;
  creditDeductionAmount: number;
  totalAmount: number;
  promotionId?: number | null;
  promoMessage?: string | null;
}
