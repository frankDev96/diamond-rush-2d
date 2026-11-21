import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const mime = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json',
  '.wasm': 'application/wasm',
  '.data': 'application/octet-stream',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml',
};

export function startWebServer(root, port = 0) {
  const rootPath = path.resolve(root);
  const server = http.createServer((request, response) => {
    let pathname;
    try {
      pathname = decodeURIComponent(new URL(request.url, 'http://localhost').pathname);
    } catch {
      response.writeHead(400).end('Bad request');
      return;
    }

    const requested = path.resolve(rootPath, `.${pathname}`);
    if (requested !== rootPath && !requested.startsWith(`${rootPath}${path.sep}`)) {
      response.writeHead(403).end('Forbidden');
      return;
    }
    fs.stat(requested, (error, stats) => {
      if (error || !stats.isFile()) {
        if (error || !stats.isDirectory()) {
          response.writeHead(404).end('Not found');
          return;
        }
      }
      const target = stats.isDirectory() ? path.join(requested, 'index.html') : requested;
      fs.stat(target, (targetError, targetStats) => {
        if (targetError || !targetStats.isFile()) {
          response.writeHead(404).end('Not found');
          return;
        }
        response.writeHead(200, {
          'Content-Type': mime[path.extname(target).toLowerCase()] || 'application/octet-stream',
          'Content-Length': targetStats.size,
          'Cache-Control': 'no-store',
        });
        fs.createReadStream(target).pipe(response);
      });
    });
  });

  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(port, '127.0.0.1', () => {
      const address = server.address();
      resolve({ server, url: `http://127.0.0.1:${address.port}` });
    });
  });
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const root = process.env.WEBGL_ROOT;
  if (!root) throw new Error('WEBGL_ROOT is required');
  const port = Number(process.env.PORT || 4179);
  const { url } = await startWebServer(root, port);
  process.stdout.write(`${url}\n`);
}
