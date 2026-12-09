import assert from 'node:assert/strict';
import { test } from 'node:test';
import { addName, divide, emptyState, generate, removeName } from './room.ts';

const names = Array.from({ length: 10 }, (_, i) => `P${i}`);

test('reparte en el número de grupos pedido, sin perder a nadie', () => {
  const groups = divide(names, { mode: 'count', value: 3 });
  assert.deepEqual(groups.map((g) => g.length).sort(), [3, 3, 4]);
  assert.deepEqual(groups.flat().sort(), [...names].sort());
});

test('respeta el máximo de personas por grupo', () => {
  const groups = divide(names, { mode: 'size', value: 4 });
  assert.deepEqual(groups.map((g) => g.length).sort(), [3, 3, 4]);
});

test('no crea grupos vacíos', () => {
  assert.equal(divide(['Ana', 'Luis'], { mode: 'count', value: 5 }).length, 2);
});

test('rechaza nombres vacíos, repetidos, largos o que no son texto', () => {
  const state = emptyState();
  assert.deepEqual(addName(state, '  Ana  '), {});
  for (const bad of ['', '   ', 'ana', 'x'.repeat(41), 42, null]) {
    assert.ok(addName(state, bad).error, String(bad));
  }
  assert.deepEqual(state.participants, ['Ana']);
});

test('rechaza peticiones de grupos no válidas', () => {
  const state = { participants: ['Ana'], groups: [] };
  for (const bad of [null, {}, { mode: 'count', value: 0 }, { mode: 'size', value: 1.5 }]) {
    assert.ok(generate(state, bad).error);
  }
});

test('al borrar a alguien también sale de su grupo', () => {
  const state = { participants: ['Ana', 'Luis'], groups: [['Ana'], ['Luis']] };
  removeName(state, 'Ana');
  assert.deepEqual(state, { participants: ['Luis'], groups: [['Luis']] });
});
