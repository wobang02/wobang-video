// Mirror of PAL in tools/pixel.py — keep the two in sync.
export const PAL: Record<string, string> = {
  K: '#1a1c2c', N: '#29366f', B: '#3b5dc9', b: '#41a6f6', c: '#73eff7', W: '#f4f4f4',
  w: '#94b0c2', g: '#566c86', d: '#333c57', Y: '#ffcd75', y: '#ffcd3c', o: '#ef7d57',
  R: '#e43b44', r: '#a22633', G: '#38b764', e: '#257179', S: '#f4c79a', s: '#d9966b',
  H: '#6b3e26', h: '#4a2a1a', P: '#5d4a6b', p: '#b13e53',
};
export const color = (c?: string) => (c ? PAL[c] ?? c : PAL.W);
export const HIGHLIGHT = PAL.y;
export const PIXEL_FONT = 'Galmuri11';
export const SANS_FONT = 'Pretendard';
