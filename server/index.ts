import { createServer } from 'node:http';
import { networkInterfaces } from 'node:os';
import { join } from 'node:path';
import express from 'express';
import { Server } from 'socket.io';
import type { ClientEvents, Reply, Result, ServerEvents } from '../shared/protocol.ts';
import { addName, clear, generate, removeName } from './room.ts';
import { load, save } from './store.ts';

const root = join(import.meta.dirname, '..');
const port = Number(process.env['PORT']) || 3000;
const dataFile = process.env['DATA_FILE'] || join(root, 'data', 'state.json');

const app = express();
app.use(express.static(join(root, 'dist', 'teamdivider', 'browser')));

const server = createServer(app);
const io = new Server<ClientEvents, ServerEvents>(server, {
  maxHttpBufferSize: 10_000,
  // Solo acepta conexiones desde la propia página, no desde otros sitios web.
  allowRequest: (req, done) => {
    const { origin, host } = req.headers;
    done(null, !origin || URL.parse(origin)?.host === host);
  },
});

const state = load(dataFile);

io.on('connection', (socket) => {
  // Quien llega tarde recibe la lista y los grupos actuales.
  socket.emit('state', state);

  const apply = (action: () => Result, reply: Reply) => {
    let result: Result;
    try {
      result = action();
      if (!result.error) {
        io.emit('state', state);
        save(dataFile, state);
      }
    } catch (error) {
      console.error(error);
      result = { error: 'El servidor no pudo completar la acción.' };
    }
    if (typeof reply === 'function') reply(result);
  };

  socket.on('addName', (name, reply) => apply(() => addName(state, name), reply));
  socket.on('removeName', (name, reply) => apply(() => removeName(state, name), reply));
  socket.on('clear', (reply) => apply(() => clear(state), reply));
  socket.on('generate', (request, reply) => apply(() => generate(state, request), reply));
});

server.listen(port, () => {
  console.log(`TeamDivider en este equipo: http://localhost:${port}`);
  for (const net of Object.values(networkInterfaces()).flat()) {
    if (net?.family === 'IPv4' && !net.internal) {
      console.log(`Desde otros equipos de tu red:  http://${net.address}:${port}`);
    }
  }
});
