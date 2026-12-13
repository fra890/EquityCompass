import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { countUp, pop } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { ArtDefs } from "../../components/Paper";
import { T, useLayout } from "../../components/Stage";
import { C, FONT_BODY, FONT_HEAD } from "../../theme";
import { CASE } from "../model";

/** One very large block where a portfolio of many small ones would be. */
export const Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const L = useLayout();
  const a = pop(frame, 0.15);
  const b = pop(frame, 1.5);
  const block = pop(frame, 1.7, 11);
  const value = countUp(frame, 0.2, 1.5, CASE.positionValue);
  return (
    <AbsoluteFill style={{ padding: `${L.tall ? 96 : 54}px 64px ${L.captionZone}px`, justifyContent: "space-between" }}>
      <div>
        <div
          style={{
            fontFamily: FONT_BODY,
            fontWeight: 700,
            fontSize: L.tall ? 27 : 23,
            letterSpacing: "0.14em",
            textTransform: "uppercase",
            color: C.navy,
            opacity: a,
          }}
        >
          Hypothetical client
        </div>
        <div
          style={{
            fontFamily: FONT_HEAD,
            fontWeight: 800,
            fontSize: L.tall ? 170 : 140,
            lineHeight: 1,
            letterSpacing: "-0.04em",
            color: C.ink,
            fontVariantNumeric: "tabular-nums",
            opacity: a,
            marginTop: 8,
          }}
        >
          {"$" + Math.round(value).toLocaleString("en-US")}
        </div>
        <div
          style={{
            fontFamily: FONT_HEAD,
            fontWeight: 800,
            fontSize: L.tall ? 120 : 96,
            lineHeight: 1.05,
            letterSpacing: "-0.03em",
            color: C.navy,
            opacity: b,
            transform: `translateY(${(1 - b) * 24}px)`,
            marginTop: L.tall ? 18 : 6,
          }}
        >
          <Highlight at={2.0}>One stock.</Highlight>
        </div>
      </div>
      <svg viewBox="0 0 1000 300" width="100%" style={{ overflow: "visible", maxHeight: L.tall ? 300 : 200 }}>
        <ArtDefs />
        {/* what a spread-out portfolio would look like: many small holdings */}
        {Array.from({ length: 18 }, (_, i) => (
          <rect
            key={i}
            x={30 + (i % 6) * 62}
            y={110 + Math.floor(i / 6) * 62}
            width={50}
            height={50}
            fill="none"
            stroke={C.ink}
            strokeWidth={3}
            strokeDasharray="6 7"
            opacity={0.45 * b}
          />
        ))}
        <T x={212} y={86} size={25} weight={700} anchor="middle" fill={C.inkSoft} opacity={b}>many holdings</T>
        {/* what this client has */}
        <g transform={`translate(700 ${300 - 250 * block})`} opacity={Math.min(1, block * 2)}>
          <g filter="url(#cut)">
            <rect x={-150} y={0} width={300} height={250 * block} fill={C.navy} />
          </g>
          <T x={0} y={130} size={40} weight={800} anchor="middle" head fill={C.white} opacity={block}>one holding</T>
        </g>
        <line x1={20} y1={300} x2={980} y2={300} stroke={C.ink} strokeWidth={4} strokeLinecap="round" opacity={b} />
      </svg>
    </AbsoluteFill>
  );
};
