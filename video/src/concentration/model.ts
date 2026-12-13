/**
 * Hypothetical concentrated-stock case for the "four ways" explainer.
 * ILLUSTRATION ONLY. The only arithmetic is the tax on selling outright,
 * at one assumed flat federal rate. Nothing here projects a return or the
 * result of any strategy. Every on-screen number is derived from this file.
 */

// FRANK: VERIFY — every value. A made-up client; no real person or company.
export const CASE = {
  positionValue: 3_000_000, // one stock
  costBasis: 300_000,
  // FRANK: VERIFY — assumed flat federal rate on the long-term gain
  // (20% long-term capital gains + 3.8% net investment income tax).
  // State tax is left out.
  taxRate: 0.238,
  // FRANK: VERIFY — collar levels are illustrative only. Real floors and
  // caps depend on option prices on the day, the term, and the stock.
  collarFloor: -0.1,
  collarCap: 0.15,
};

export function computeCase(c = CASE) {
  const gain = c.positionValue - c.costBasis;
  const taxIfSold = gain * c.taxRate;
  const afterTax = c.positionValue - taxIfSold;
  return {
    gain,
    taxIfSold,
    afterTax,
    taxShare: taxIfSold / c.positionValue,
    basisShare: c.costBasis / c.positionValue,
    floorValue: c.positionValue * (1 + c.collarFloor),
    capValue: c.positionValue * (1 + c.collarCap),
  };
}

export const K = computeCase();

/** 2700000 -> "2.7", 2357400 -> "2.36" */
const trimmed = (n: number, digits: number) => String(Number(n.toFixed(digits)));
const millions = (n: number) => "$" + trimmed(n / 1_000_000, 2) + " million";
const short = (n: number) =>
  n >= 1_000_000 ? "$" + trimmed(n / 1_000_000, 2) + "M" : "$" + Math.round(n / 1000) + "K";
const pct = (n: number, digits = 0) => trimmed(n * 100, digits) + "%";

/** Display strings used on screen (rounded). */
export const D = {
  position: millions(CASE.positionValue),
  positionShort: short(CASE.positionValue),
  basis: "$" + CASE.costBasis.toLocaleString("en-US"),
  basisShort: short(CASE.costBasis),
  gain: millions(K.gain),
  gainShort: short(K.gain),
  taxRate: pct(CASE.taxRate, 1),
  tax: "$" + (Math.round(K.taxIfSold / 1000) * 1000).toLocaleString("en-US"),
  taxShort: short(K.taxIfSold),
  afterTax: millions(K.afterTax),
  afterTaxShort: short(K.afterTax),
  floor: pct(CASE.collarFloor),
  cap: "+" + pct(CASE.collarCap),
};
