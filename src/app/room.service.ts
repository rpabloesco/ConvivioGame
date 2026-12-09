import { Injectable, signal } from '@angular/core';
import { io, Socket } from 'socket.io-client';
import type {
  ClientEvents,
  GroupRequest,
  Result,
  RoomState,
  ServerEvents,
} from '../../shared/protocol';

/** Conexión con el servidor. El estado de la sala siempre viene de él. */
@Injectable({ providedIn: 'root' })
export class RoomService {
  readonly state = signal<RoomState>({ participants: [], groups: [] });
  readonly connected = signal(false);

  private readonly socket: Socket<ServerEvents, ClientEvents> = io();

  constructor() {
    this.socket.on('connect', () => this.connected.set(true));
    this.socket.on('disconnect', () => this.connected.set(false));
    this.socket.on('state', (state) => this.state.set(state));
  }

  addName(name: string): Promise<Result> {
    return new Promise((resolve) => this.socket.emit('addName', name, resolve));
  }

  removeName(name: string): Promise<Result> {
    return new Promise((resolve) => this.socket.emit('removeName', name, resolve));
  }

  clear(): Promise<Result> {
    return new Promise((resolve) => this.socket.emit('clear', resolve));
  }

  generate(request: GroupRequest): Promise<Result> {
    return new Promise((resolve) => this.socket.emit('generate', request, resolve));
  }
}
