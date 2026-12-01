// Cactus desk entrypoint (Node 22, standard library only).
//
// The entry is the X post with the desk video; this file only delivers
// POST.json — the pointer to that post — into the grader output so the
// house can read the post's counts from X. It prints nothing on success
// and fails loudly on anything wrong.
//
// Local rehearsal without the sandbox paths:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

function whyFailed(value: unknown): string {
  return value instanceof Error ? value.message : String(value);
}

function die(detail: string): never {
  console.error(detail);
  process.exit(1);
}

function main(): void {
  const botDir = resolve(process.env.MAKEFUN_BOT_DIR ?? '/bot');
  const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? '/output');
  try {
    mkdirSync(outDir, { recursive: true });
  } catch (problem) {
    die(`cannot prepare ${outDir}: ${whyFailed(problem)}`);
  }
  const origin = join(botDir, 'POST.json');
  let raw: string;
  try {
    raw = readFileSync(origin, 'utf8');
  } catch (problem) {
    die(`cannot read POST.json at ${origin}: ${whyFailed(problem)}`);
  }
  let pointer: unknown;
  try {
    pointer = JSON.parse(raw);
  } catch (problem) {
    die(`POST.json at ${origin} is not JSON: ${whyFailed(problem)}`);
  }
  const shapeOk =
    typeof pointer === 'object' &&
    pointer !== null &&
    !Array.isArray(pointer) &&
    typeof (pointer as { url?: unknown }).url === 'string' &&
    ((pointer as { url: string }).url as string).length > 0;
  if (!shapeOk) {
    // A placeholder, an empty object, or a blank url would parse fine yet
    // name no post. Refuse it here rather than shipping a dead pointer.
    die('POST.json must be a JSON object with a non-empty "url" string');
  }
  const staging = join(outDir, `.POST.json.staging-${process.pid}`);
  const destination = join(outDir, 'POST.json');
  try {
    writeFileSync(staging, raw);
    renameSync(staging, destination);
  } catch (problem) {
    die(`cannot publish POST.json to ${destination}: ${whyFailed(problem)}`);
  }
}

main();
