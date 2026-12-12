/** VietQR bank-transfer helpers. Pure functions, no I/O. */

export interface VietQrParams {
  /** VietQR bank BIN or short code, e.g. "970436". */
  bank: string;
  account: string;
  accountName: string;
  /** VND amount. Omitted from the URL when undefined. */
  amount?: number;
  /** Transfer note (addInfo). Omitted from the URL when undefined or empty. */
  note?: string;
}

export interface PaymentConfig {
  enabled: boolean;
  bank?: string;
  account?: string;
  accountName?: string;
}

export type ReadyPayment = PaymentConfig & { bank: string; account: string; accountName: string };

/** Build a VietQR compact2 image URL. Only the parameters that are given are included. */
export function vietQrUrl({ bank, account, accountName, amount, note }: VietQrParams): string {
  const path = `${encodeURIComponent(bank)}-${encodeURIComponent(account)}-compact2.png`;
  const params: string[] = [`accountName=${encodeURIComponent(accountName)}`];
  if (amount !== undefined) params.push(`amount=${encodeURIComponent(String(amount))}`);
  if (note) params.push(`addInfo=${encodeURIComponent(note)}`);
  return `https://img.vietqr.io/image/${path}?${params.join('&')}`;
}

const filled = (v: unknown): v is string => typeof v === 'string' && v.trim() !== '';

/** True only when payment is enabled and bank, account and account name are all filled in. */
export function paymentReady(cfg: PaymentConfig): cfg is ReadyPayment {
  return cfg.enabled === true && filled(cfg.bank) && filled(cfg.account) && filled(cfg.accountName);
}
