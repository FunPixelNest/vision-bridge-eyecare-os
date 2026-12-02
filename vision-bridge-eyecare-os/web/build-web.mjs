// Builds the deployable web app into dist/: node web/build-web.mjs
// No dependencies. Copies index.html + web/public/* and stamps a build id into sw.js so browsers pick up new versions.
import { createHash } from 'node:crypto';
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const dist = join(root, 'dist');
const html = readFileSync(join(root, 'index.html'));
const build = '1.5-' + createHash('sha256').update(html).digest('hex').slice(0, 10);

rmSync(dist, { recursive: true, force: true });
mkdirSync(dist, { recursive: true });
cpSync(join(root, 'web', 'public'), dist, { recursive: true });
writeFileSync(join(dist, 'index.html'), html);
const sw = join(dist, 'sw.js');
writeFileSync(sw, readFileSync(sw, 'utf8').replaceAll('__BUILD__', build));

const list = d => readdirSync(d).flatMap(f => statSync(join(d, f)).isDirectory() ? list(join(d, f)) : [join(d, f)]);
const files = list(dist);
const bytes = files.reduce((n, f) => n + statSync(f).size, 0);
console.log(`Built ${files.length} files (${Math.round(bytes / 1024)} KB) into ${relative(root, dist)}/ — build ${build}`);
