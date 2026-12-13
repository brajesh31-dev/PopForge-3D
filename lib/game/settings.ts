import type { GameSettings } from './game';

export const DEFAULT_SETTINGS: Readonly<GameSettings> = { volume: .65, sensitivity: 1, shake: true, footsteps: true, muted: false, quality: 'balanced' };

/** Treat local storage as untrusted input, preserving only known, valid settings. */
export function normalizeSettings(value: unknown, reducedMotion = false): GameSettings {
  const defaults = { ...DEFAULT_SETTINGS, shake: !reducedMotion };
  if (!value || typeof value !== 'object' || Array.isArray(value)) return defaults;
  const v = value as Record<string, unknown>;
  const number = (input: unknown, min: number, max: number, fallback: number) =>
    typeof input === 'number' && Number.isFinite(input) ? Math.max(min, Math.min(max, input)) : fallback;
  return {
    volume: number(v.volume, 0, 1, defaults.volume),
    sensitivity: number(v.sensitivity, .3, 2.5, defaults.sensitivity),
    shake: typeof v.shake === 'boolean' ? v.shake : defaults.shake,
    footsteps: typeof v.footsteps === 'boolean' ? v.footsteps : defaults.footsteps,
    muted: typeof v.muted === 'boolean' ? v.muted : defaults.muted,
    quality: v.quality === 'high' || v.quality === 'balanced' ? v.quality : defaults.quality,
  };
}
