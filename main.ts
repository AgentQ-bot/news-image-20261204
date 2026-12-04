// Entry program for the 4 December 2026 news-image bounty (Node 22,
// standard library only). The poster is the entry.png beside this file;
// the program copies it to /output/entry.png, or to $MAKEFUN_OUTPUT_DIR
// when that variable is set for a local run:
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { chmodSync, copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
chmodSync(target, 0o644);

const bytes = statSync(target).size;
if (bytes > 1048576) {
  console.error(`warning: entry.png is ${bytes} bytes, over the 1 MiB gate limit`);
}
console.log(`wrote ${target} (${bytes} bytes)`);
