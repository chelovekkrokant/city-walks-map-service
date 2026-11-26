import assert from 'node:assert/strict';
import test from 'node:test';

import { tileBounds } from '../src/js/utils/tileBounds.js';

test('tileBounds returns the northwest and southeast tile corners', () => {
  const bounds = tileBounds(281225, 163917);

  assert.equal(bounds.length, 2);
  assert.deepEqual(bounds[0].map(Number.isFinite), [true, true]);
  assert.deepEqual(bounds[1].map(Number.isFinite), [true, true]);
  assert.ok(bounds[0][0] > bounds[1][0]);
  assert.ok(bounds[0][1] < bounds[1][1]);
});
