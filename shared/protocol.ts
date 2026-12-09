// Tipos que comparten el navegador y el servidor.

export const MAX_NAME_LENGTH = 40;
export const MAX_PARTICIPANTS = 500;

/** `count`: cuántos grupos formar. `size`: máximo de personas por grupo. */
export type GroupMode = 'count' | 'size';

export interface GroupRequest {
  mode: GroupMode;
  value: number;
}

export interface RoomState {
  participants: string[];
  groups: string[][];
}

/** Respuesta del servidor: sin `error`, la acción se aplicó. */
export interface Result {
  error?: string;
}

export type Reply = (result: Result) => void;

export interface ClientEvents {
  addName: (name: string, reply: Reply) => void;
  removeName: (name: string, reply: Reply) => void;
  clear: (reply: Reply) => void;
  generate: (request: GroupRequest, reply: Reply) => void;
}

export interface ServerEvents {
  state: (state: RoomState) => void;
}
