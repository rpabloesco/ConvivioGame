import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import type { RoomState } from '../shared/protocol.ts';
import { emptyState } from './room.ts';

export function load(file: string): RoomState {
  if (!existsSync(file)) return emptyState();
  try {
    const data = JSON.parse(readFileSync(file, 'utf8'));
    if (Array.isArray(data.participants) && Array.isArray(data.groups)) return data;
  } catch {
    // Se trata abajo igual que un contenido inesperado.
  }
  renameSync(file, `${file}.bad`);
  console.warn(`No se pudo leer ${file}; se guardó una copia en ${file}.bad`);
  return emptyState();
}

export function save(file: string, state: RoomState): void {
  mkdirSync(dirname(file), { recursive: true });
  // Escribir y renombrar evita dejar el archivo a medias si el proceso se corta.
  writeFileSync(`${file}.tmp`, JSON.stringify(state, null, 2));
  renameSync(`${file}.tmp`, file);
}
