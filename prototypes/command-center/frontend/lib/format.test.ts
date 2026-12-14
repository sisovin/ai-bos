import { test } from "node:test";
import assert from "node:assert/strict";
import { digits, phnomPenh } from "./format.ts";

test("khmer digits only when asked", () => {
  assert.equal(digits(2026, true), "២០២៦");
  assert.equal(digits(2026, false), "2026");
});

test("UTC converts to Asia/Phnom_Penh (UTC+7)", () => {
  assert.equal(phnomPenh("2026-12-14T13:27:38Z", false), "14/12/2026 20:27");
  assert.equal(phnomPenh("2026-12-31T20:00:00Z", false), "01/01/2027 03:00");
});

test("missing or invalid timestamps stay visibly missing", () => {
  assert.equal(phnomPenh(null, true), "—");
  assert.equal(phnomPenh("not-a-date", true), "—");
});
