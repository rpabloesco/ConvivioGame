import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { MAX_NAME_LENGTH } from '../../shared/protocol';
import type { GroupMode, Result } from '../../shared/protocol';
import { RoomService } from './room.service';

@Component({
  imports: [FormsModule],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly room = inject(RoomService);
  protected readonly maxLength = MAX_NAME_LENGTH;
  protected readonly error = signal('');

  protected readonly name = signal('');
  protected readonly mode = signal<GroupMode>('count');
  protected readonly value = signal<number | null>(2);

  protected async add(): Promise<void> {
    const name = this.name();
    const result = await this.run(this.room.addName(name));
    // Conserva el texto si hubo error, para poder corregirlo.
    if (!result.error && this.name() === name) this.name.set('');
  }

  protected remove(name: string): void {
    void this.run(this.room.removeName(name));
  }

  protected clear(): void {
    if (confirm('¿Vaciar la lista para todos?')) void this.run(this.room.clear());
  }

  protected generate(): void {
    void this.run(this.room.generate({ mode: this.mode(), value: this.value() ?? 0 }));
  }

  private async run(action: Promise<Result>): Promise<Result> {
    this.error.set('');
    const result = await action;
    this.error.set(result.error ?? '');
    return result;
  }
}
