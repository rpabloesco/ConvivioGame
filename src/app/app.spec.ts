import { signal } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import type { RoomState } from '../../shared/protocol';
import { App } from './app';
import { RoomService } from './room.service';

describe('App', () => {
  it('muestra participantes y grupos, tratando los nombres como texto', async () => {
    const name = '<img src=x onerror=alert(1)>';
    const room = {
      state: signal<RoomState>({ participants: [name], groups: [[name]] }),
      connected: signal(true),
    };
    TestBed.configureTestingModule({ providers: [{ provide: RoomService, useValue: room }] });

    const fixture = TestBed.createComponent(App);
    await fixture.whenStable();
    const page = fixture.nativeElement as HTMLElement;

    expect(page.querySelector('.participantes span')?.textContent).toBe(name);
    expect(page.querySelector('.grupos li')?.textContent).toBe(name);
    expect(page.querySelector('img')).toBeNull();
  });
});
