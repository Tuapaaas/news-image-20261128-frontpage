// main.ts — entrypoint for news-image-20261128.
//
// Copies the front-page image (entry.png, held in this repository) to
// $MAKEFUN_OUTPUT_DIR/entry.png (default /output). The copy is byte for
// byte identical, so two runs always write the same bytes. No network,
// no secrets, no dynamic code.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

// The source file is fixed in this repository, so the copy is
// deterministic: every run writes the same bytes to the same path.
const here = dirname(fileURLToPath(import.meta.url));
const source = resolve(here, "entry.png");
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const written = statSync(target).size;
const expected = statSync(source).size;
if (written !== expected) {
  throw new Error(
    `entry.png copy mismatch: wrote ${written} bytes, expected ${expected}`,
  );
}
console.log(`wrote ${target} (${written} bytes)`);
