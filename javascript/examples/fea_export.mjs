/**
 * Problem: Demonstrate `feaExport` for HENSTRUCT screening (not certification).
 * Inputs: SI units unless noted. Set HENSTRUCT_API_KEY in environment.
 * Steps: instantiate Client → call `feaExport` → write results/../results/fea_export.json
 * Trust/HOLD: inspect decisionGate and holdCodes in the JSON response.
 */
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { Client } from "@hendoi/henstruct";

const __dirname = dirname(fileURLToPath(import.meta.url));
const RESULTS = join(__dirname, "..", "..", "results");
mkdirSync(RESULTS, { recursive: true });

const client = new Client({ apiKey: process.env.HENSTRUCT_API_KEY || "offline-mock-key" });

async function main() {
  let out;
  try {
    out = await client.feaExport();
  } catch (e) {
    out = { mock: true, method: "feaExport", message: String(e.message || e) };
  }
  writeFileSync(join(RESULTS, "fea_export.json"), JSON.stringify(out, null, 2));
}

main();
