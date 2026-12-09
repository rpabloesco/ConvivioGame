import { randomInt } from 'node:crypto';
import { MAX_NAME_LENGTH, MAX_PARTICIPANTS } from '../shared/protocol.ts';
import type { GroupRequest, Result, RoomState } from '../shared/protocol.ts';

export function emptyState(): RoomState {
  return { participants: [], groups: [] };
}

export function addName(state: RoomState, input: unknown): Result {
  const name = typeof input === 'string' ? input.trim().replace(/\s+/g, ' ') : '';
  if (!name) return { error: 'Ingresa un nombre válido.' };
  if (name.length > MAX_NAME_LENGTH) {
    return { error: `El nombre admite máximo ${MAX_NAME_LENGTH} caracteres.` };
  }
  const key = name.toLocaleLowerCase('es');
  if (state.participants.some((p) => p.toLocaleLowerCase('es') === key)) {
    return { error: `"${name}" ya está en la lista.` };
  }
  if (state.participants.length >= MAX_PARTICIPANTS) return { error: 'La lista está llena.' };
  state.participants.push(name);
  return {};
}

export function removeName(state: RoomState, name: unknown): Result {
  const index = state.participants.findIndex((p) => p === name);
  if (index === -1) return { error: 'Ese nombre ya no está en la lista.' };
  state.participants.splice(index, 1);
  state.groups = state.groups
    .map((group) => group.filter((p) => p !== name))
    .filter((group) => group.length > 0);
  return {};
}

export function clear(state: RoomState): Result {
  state.participants = [];
  state.groups = [];
  return {};
}

export function generate(state: RoomState, request: unknown): Result {
  const { mode, value } = (request ?? {}) as Partial<GroupRequest>;
  if (
    (mode !== 'count' && mode !== 'size') ||
    typeof value !== 'number' ||
    !Number.isInteger(value) ||
    value < 1
  ) {
    return { error: 'Indica un número entero mayor que cero.' };
  }
  if (state.participants.length === 0) return { error: 'Agrega participantes primero.' };
  state.groups = divide(state.participants, { mode, value });
  return {};
}

/** Reparte al azar en grupos parejos (difieren máximo en una persona), sin grupos vacíos. */
export function divide(names: readonly string[], { mode, value }: GroupRequest): string[][] {
  // Fisher-Yates sobre una copia: no altera el orden de la lista original.
  const shuffled = [...names];
  for (let i = shuffled.length - 1; i > 0; i--) {
    const j = randomInt(i + 1);
    [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
  }
  const total = mode === 'count' ? Math.min(value, names.length) : Math.ceil(names.length / value);
  const groups: string[][] = Array.from({ length: total }, () => []);
  shuffled.forEach((name, i) => groups[i % total].push(name));
  return groups;
}
