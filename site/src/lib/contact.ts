/**
 * Contact links for the calligrapher, built from site.config.ts. Every field is optional and nothing is shown
 * for an empty or malformed one, so a typo in the config can never render a broken or unsafe link.
 */
export interface Contact {
  /** A phone number as people write it, e.g. "0912 345 678" or "+84 912 345 678". */
  phone?: string;
  /** The Zalo number, when it differs from the phone. Falls back to `phone`. */
  zalo?: string;
  email?: string;
}

export type ContactKind = 'phone' | 'zalo' | 'email';
export interface ContactLink {
  kind: ContactKind;
  /** What the visitor reads, e.g. "0912 345 678". */
  text: string;
  href: string;
}

/** Digits only, with a leading country code (84) in place of a leading 0. Null unless it looks like a phone number. */
export function phoneDigits(raw: string | undefined): string | null {
  const s = (raw ?? '').trim();
  if (!/^\+?[0-9][0-9 .\-()]{7,20}$/.test(s)) return null;
  let d = s.replace(/\D/g, '');
  if (d.startsWith('0')) d = `84${d.slice(1)}`;
  return d.length >= 9 && d.length <= 15 ? d : null;
}

/** A conservative email check: one @, no spaces or angle brackets, a dot in the domain. */
export function validEmail(raw: string | undefined): string | null {
  const s = (raw ?? '').trim();
  return /^[^\s@<>"']+@[^\s@<>"']+\.[^\s@<>"']+$/.test(s) ? s : null;
}

export function contactLinks(contact: Contact | undefined): ContactLink[] {
  const links: ContactLink[] = [];
  const phone = phoneDigits(contact?.phone);
  if (phone) links.push({ kind: 'phone', text: contact!.phone!.trim(), href: `tel:+${phone}` });
  const zaloRaw = contact?.zalo?.trim() ? contact.zalo : contact?.phone;
  const zalo = phoneDigits(zaloRaw);
  if (zalo) links.push({ kind: 'zalo', text: zaloRaw!.trim(), href: `https://zalo.me/${zalo}` });
  const email = validEmail(contact?.email);
  if (email) links.push({ kind: 'email', text: email, href: `mailto:${email}` });
  return links;
}
