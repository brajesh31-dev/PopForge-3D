import test from 'node:test';
import assert from 'node:assert/strict';
import { DEFAULT_SETTINGS, normalizeSettings } from '../lib/game/settings';

await test('missing and malformed saved settings use safe defaults', () => {
  for (const value of [null, false, 'invalid', [], 42]) assert.deepEqual(normalizeSettings(value), DEFAULT_SETTINGS);
  assert.equal(normalizeSettings(null, true).shake, false);
  assert.deepEqual(normalizeSettings({ volume: 'loud', sensitivity: null, muted: 1, quality: 'bad', shake: 'yes' }), DEFAULT_SETTINGS);
});
await test('settings clamp out-of-range numbers and discard unknown fields', () => {
  assert.deepEqual(normalizeSettings({volume: 9, sensitivity: -1, shake: false, muted: true, footsteps: false, quality: 'high', extra: 'ignored'}), {
    volume: 1, sensitivity: .3, shake: false, muted: true, footsteps: false, quality: 'high'
  });
  assert.equal(normalizeSettings({volume: NaN, sensitivity: Infinity}).sensitivity, 1);
  assert.equal(normalizeSettings({shake: true}, true).shake, true);
});
