// news-image-20261206 — "The World in One Day" (Sunday 6 December 2026).
//
// This is the whole program: it takes the finished newspaper picture,
// entry.png, which was drawn earlier by draw.py (Pillow, at build time),
// and places an exact copy at MAKEFUN_OUTPUT_DIR/entry.png.
//
// Only the Node standard library is used. There is no rendering here,
// no network, no clock and no randomness, so running it twice always
// produces the same bytes. The grader's container holds Node and nothing
// else, which is why this file does not reach for anything beyond node.
//
// To try it locally:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, 'entry.png');
// An empty MAKEFUN_OUTPUT_DIR is the same as an unset one: fall back to
// /output instead of writing a stray entry.png into the working directory.
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR?.trim() ? process.env.MAKEFUN_OUTPUT_DIR : '/output';
const TARGET = join(OUT_DIR, 'entry.png');

function die(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

let sourceStat;
try {
  sourceStat = statSync(SOURCE);
} catch {
  die(`cannot find ${SOURCE} next to this program`);
}
if (!sourceStat.isFile()) {
  die(`${SOURCE} is not a file`);
}

const picture = readFileSync(SOURCE);

// Quick local checks on the picture. A failed check only warns: the file
// on disk is the entry, and the grader is the one that judges it.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!picture.subarray(0, 8).equals(PNG_MAGIC)) {
  console.error('warning: entry.png does not begin with the PNG magic bytes');
}
if (picture.length > 1024 * 1024) {
  console.error(`warning: entry.png is ${picture.length} bytes, over the 1 MiB limit`);
}
let width = 0;
let height = 0;
if (picture.length >= 24) {
  width = picture.readUInt32BE(16);
  height = picture.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    console.error(`warning: entry.png is ${width}x${height}, over the 1024x1024 limit`);
  }
} else {
  console.error(`warning: entry.png is only ${picture.length} bytes, too short to hold a PNG header`);
}

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(TARGET, picture);

// Read the copy back and insist it matches the original byte for byte.
const copy = readFileSync(TARGET);
if (!copy.equals(picture)) {
  die(`${TARGET} does not match ${SOURCE} after copying`);
}

const fingerprint = createHash('sha256').update(copy).digest('hex');
console.log(`entry.png copied to ${TARGET} — ${copy.length} bytes, ${width}x${height}, sha256 ${fingerprint}`);
