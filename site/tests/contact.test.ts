import { describe, expect, it } from 'vitest';
import { contactLinks, phoneDigits, validEmail } from '../src/lib/contact';

describe('contactLinks', () => {
  it('shows nothing while no contact is set', () => {
    expect(contactLinks(undefined)).toEqual([]);
    expect(contactLinks({})).toEqual([]);
  });

  it('turns a Vietnamese phone number into tel and Zalo links with the country code', () => {
    expect(contactLinks({ phone: '0912 345 678' })).toEqual([
      { kind: 'phone', text: '0912 345 678', href: 'tel:+84912345678' },
      { kind: 'zalo', text: '0912 345 678', href: 'https://zalo.me/84912345678' },
    ]);
  });

  it('keeps a number that already has a country code', () => {
    expect(phoneDigits('+84 912 345 678')).toBe('84912345678');
  });

  it('uses a separate Zalo number when given', () => {
    const links = contactLinks({ phone: '0912 345 678', zalo: '0987 654 321' });
    expect(links.map((l) => l.href)).toEqual(['tel:+84912345678', 'https://zalo.me/84987654321']);
  });

  it('builds a mailto link from a valid email', () => {
    expect(contactLinks({ email: 'quy@example.com' })).toEqual([
      { kind: 'email', text: 'quy@example.com', href: 'mailto:quy@example.com' },
    ]);
  });

  it('drops malformed values instead of rendering a broken or unsafe link', () => {
    expect(phoneDigits('call me')).toBeNull();
    expect(phoneDigits('javascript:alert(1)')).toBeNull();
    expect(validEmail('not an email')).toBeNull();
    expect(validEmail('a@b.c"><script>')).toBeNull();
    expect(contactLinks({ phone: 'abc', email: 'x' })).toEqual([]);
  });
});
