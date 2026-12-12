import { describe, expect, it } from 'vitest';
import { paymentReady, vietQrUrl } from '../src/lib/vietqr';

const base = { bank: '970436', account: '0123456789', accountName: 'NGUYEN VAN A' };

describe('vietQrUrl', () => {
  it('builds the compact2 URL with accountName only when no optional fields are given', () => {
    expect(vietQrUrl(base)).toBe(
      'https://img.vietqr.io/image/970436-0123456789-compact2.png?accountName=NGUYEN%20VAN%20A',
    );
  });

  it('adds amount and addInfo when given', () => {
    const url = vietQrUrl({ ...base, amount: 50000, note: 'Xin chu' });
    expect(url).toBe(
      'https://img.vietqr.io/image/970436-0123456789-compact2.png?accountName=NGUYEN%20VAN%20A&amount=50000&addInfo=Xin%20chu',
    );
  });

  it('omits amount when undefined and addInfo when empty', () => {
    const url = vietQrUrl({ ...base, note: '' });
    expect(url).not.toContain('amount=');
    expect(url).not.toContain('addInfo=');
  });

  it('URL-encodes Vietnamese diacritics and reserved characters in the note and name', () => {
    const url = vietQrUrl({ ...base, accountName: 'Trần Thị B & C', note: 'Mừng xuân, lộc & phúc' });
    expect(url).toContain('accountName=Tr%E1%BA%A7n%20Th%E1%BB%8B%20B%20%26%20C');
    expect(url).toContain('addInfo=M%E1%BB%ABng%20xu%C3%A2n%2C%20l%E1%BB%99c%20%26%20ph%C3%BAc');
    expect(decodeURIComponent(url.split('addInfo=')[1])).toBe('Mừng xuân, lộc & phúc');
  });

  it('encodes the path segments', () => {
    const url = vietQrUrl({ ...base, account: 'A/B 1' });
    expect(url.startsWith('https://img.vietqr.io/image/970436-A%2FB%201-compact2.png?')).toBe(true);
  });
});

describe('paymentReady', () => {
  const full = { enabled: true, ...base };

  it('is false when disabled, even with a full config', () => {
    expect(paymentReady({ ...full, enabled: false })).toBe(false);
  });

  it('is false for an empty config', () => {
    expect(paymentReady({ enabled: false })).toBe(false);
    expect(paymentReady({ enabled: true })).toBe(false);
  });

  it('is false for a partial config', () => {
    expect(paymentReady({ enabled: true, bank: '970436', account: '0123' })).toBe(false);
    expect(paymentReady({ enabled: true, bank: '970436', accountName: 'A' })).toBe(false);
    expect(paymentReady({ enabled: true, account: '0123', accountName: 'A' })).toBe(false);
  });

  it('is false when a field is empty or whitespace only', () => {
    expect(paymentReady({ ...full, bank: '' })).toBe(false);
    expect(paymentReady({ ...full, account: '   ' })).toBe(false);
  });

  it('is true only when enabled and all three fields are non-empty', () => {
    expect(paymentReady(full)).toBe(true);
  });
});
