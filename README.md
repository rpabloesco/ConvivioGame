# TeamDivider

Aplicación web para separar personas en grupos al azar. Corre en tu equipo y los demás
pueden entrar desde la misma red. Hecha con Angular, TypeScript, Express y Socket.IO.

## Uso

Requiere Node.js 22.22.3+, 24.15+ o 26+.

```bash
npm install
npm start
```

La terminal muestra la dirección para este equipo (`http://localhost:3000`) y las
direcciones para los demás equipos de la red. En Windows, permite el acceso en redes
privadas si el firewall lo pregunta.

La lista y los grupos se guardan en `data/state.json`.

Cualquiera que entre a la página puede quitar nombres, vaciar la lista y generar
grupos: úsala solo en redes de confianza.

## Desarrollo

En dos terminales:

```bash
npm run dev:server   # servidor en el puerto 3000
npm run dev          # Angular en http://localhost:4200
```

Comprobaciones: `npm test` y `npm run typecheck`.

## Estructura

| Carpeta   | Contenido                              |
| --------- | -------------------------------------- |
| `src/`    | Página en Angular                      |
| `server/` | Servidor, reparto de grupos y guardado |
| `shared/` | Tipos comunes                          |
