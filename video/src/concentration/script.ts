import type { Line } from "../lib/buildTimeline";
import { D } from "./model";

export const SCENE_IDS = [
  "hook",
  "problem",
  "sell",
  "collar",
  "borrow",
  "longShort",
  "compare",
  "principle",
  "disclosure",
  "endcard",
] as const;
export type SceneId = (typeof SCENE_IDS)[number];

/** Captions, in order. [[double brackets]] highlight a phrase. Numbers come from model.ts. */
export const SCRIPT: Record<SceneId, Line[]> = {
  hook: [
    { text: `${D.position}. One stock.`, hero: true, secs: 3.4 },
    { text: "A [[hypothetical]] client. Four ways to handle a concentrated position." },
  ],
  problem: [
    { text: `The shares cost ${D.basis}. They are worth ${D.position}. That is ${D.gain} of untaxed gain.` },
    { text: "Sell, and the gain is taxed. Hold, and one company decides the outcome." },
  ],
  sell: [
    {
      text: `1. Sell outright. At an assumed ${D.taxRate} federal rate: ${D.gainShort} x ${D.taxRate} = [[about ${D.tax}]] of tax.`,
    },
    { text: `About ${D.afterTax} is left to diversify. Simple and final. The tax is paid now.` },
  ],
  collar: [
    { text: "2. A collar. Buy a put for a floor. Sell a call to pay for it. The call [[caps the upside]]." },
    {
      text: "No sale, so no tax today. But gains above the cap are given up, the options expire, and it is still one stock.",
    },
  ],
  borrow: [
    { text: "3. Borrow against it. A box spread is an options trade that works like a loan, backed by the account." },
    { text: "Cash without selling. But the loan comes due, and a falling stock can [[force a sale]] at a bad time." },
  ],
  longShort: [
    {
      text: "4. Long-short. The shares back a portfolio of long and short positions, built to realize losses along the way.",
    },
    {
      text: "Those losses can offset gains as the stock is sold down over years. It adds leverage and short-selling risk, and [[losses are not assured]].",
    },
  ],
  compare: [{ text: "Four paths. Each trades tax, risk, and time differently. Many plans use more than one." }],
  principle: [{ text: "There is no free exit. Only trade-offs you choose on purpose.", hero: true, secs: 4.6 }],
  disclosure: [],
  endcard: [],
};

export const DISCLOSURE_TEXT =
  "Hypothetical example for illustration only. Not a recommendation of any strategy. Options, margin, short selling, and leverage involve significant risk, including losses greater than the amount invested, and are not suitable for all investors.";

export const DISCLOSURE_FIRM_LINE =
  "Tax rates and rules are simplified assumptions. Not investment, tax, or legal advice. Tidemark, LLC is an SEC-registered investment adviser. Registration does not imply a certain level of skill or training. Investing involves risk, including loss of principal.";

/** Small line shown at the bottom of every scene. */
export const FOOTER_DISCLOSURE =
  "Hypothetical illustration. Not a recommendation or investment, tax, or legal advice. Options, margin, short selling, and leverage involve significant risk, including loss of principal. Full disclosure at end.";

/** Tagline on the logo card. */
export const TAGLINE = "Equity comp and concentrated stock planning.";

export const kicker = (n: number) => `Hypothetical · option ${n} of 4`;
