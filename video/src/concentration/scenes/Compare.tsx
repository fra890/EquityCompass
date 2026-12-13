import React from "react";
import { useCurrentFrame } from "remotion";
import { pop } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { Stage, T } from "../../components/Stage";
import { C } from "../../theme";

const ROWS = [
  { name: "Sell outright", tax: "All of it", one: "No", watch: "the tax bill" },
  { name: "Collar", tax: "None today", one: "Yes, in a band", watch: "capped upside, expiry" },
  { name: "Borrow (box spread)", tax: "None today", one: "Yes", watch: "margin calls, repayment" },
  { name: "Long-short", tax: "Spread over years", one: "Shrinking", watch: "leverage, short risk" },
];
const COL = [56, 350, 590, 780];
const TOP = 150;
const RH = 128;

/** The four paths side by side. */
export const Compare: React.FC = () => {
  const frame = useCurrentFrame();
  const head = pop(frame, 0.2);
  return (
    <Stage kicker="Hypothetical · side by side" title={<>Four paths. <Highlight at={1.0}>Four trade-offs.</Highlight></>}>
      <g opacity={head}>
        <T x={COL[1]} y={TOP - 34} size={22} weight={800} fill={C.inkSoft} letterSpacing="0.08em">TAX NOW</T>
        <T x={COL[2]} y={TOP - 34} size={22} weight={800} fill={C.inkSoft} letterSpacing="0.08em">STILL 1 STOCK</T>
        <T x={COL[3]} y={TOP - 34} size={22} weight={800} fill={C.inkSoft} letterSpacing="0.08em">WATCH FOR</T>
      </g>
      {ROWS.map((r, i) => {
        const p = pop(frame, 0.5 + i * 0.75);
        const y = TOP + i * RH;
        const watch = r.watch.split(", ");
        return (
          <g key={i} opacity={p} transform={`translate(${(1 - p) * -24} 0)`}>
            <g filter="url(#cutSoft)">
              <rect x={40} y={y} width={920} height={RH - 16} fill={C.white} />
            </g>
            <rect x={40} y={y} width={14} height={RH - 16} fill={C.navy} />
            <T x={COL[0] + 20} y={y + 46} size={22} weight={800} fill={C.navy}>{i + 1}</T>
            <T x={COL[0] + 20} y={y + 86} size={r.name.length > 14 ? 26 : 32} weight={800} head>{r.name}</T>
            <T x={COL[1]} y={y + 68} size={24} weight={700} fill={i === 0 ? C.red : C.ink}>{r.tax}</T>
            <T x={COL[2]} y={y + 68} size={24} weight={700}>{r.one}</T>
            {watch.map((w, k) => (
              <T key={k} x={COL[3]} y={y + (watch.length > 1 ? 52 : 68) + k * 32} size={23} weight={600} fill={C.inkSoft}>
                {w}
              </T>
            ))}
          </g>
        );
      })}
    </Stage>
  );
};
