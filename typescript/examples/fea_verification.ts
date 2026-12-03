/**
 * Problem: TypeScript example for `feaVerification` (HENSTRUCT 0.1.8).
 * Screening only — not certification CFD/FEA.
 */
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { Client } from "@hendoi/henstruct";

const __dirname = dirname(fileURLToPath(import.meta.url));
const RESULTS = join(__dirname, "..", "..", "results");
mkdirSync(RESULTS, { recursive: true });

async function main(): Promise<void> {
  const client = new Client({ apiKey: process.env.HENSTRUCT_API_KEY ?? "offline-mock-key" });
  let out: Record<string, unknown>;
  try {
    out = (await (client as any).feaVerification()) as Record<string, unknown>;
  } catch (e) {
    const err = e as Error;
    out = { mock: true, method: "feaVerification", message: err.message };
  }
  writeFileSync(join(RESULTS, "fea_verification_ts.json"), JSON.stringify(out, null, 2));
}

void main();
