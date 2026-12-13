import React from "react";
import { useCurrentFrame } from "remotion";
import { pop, prog, easeOut, lerp } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { Stage, T } from "../../components/Stage";
import { C } from "../../theme";
import { D, K } from "../model";
import { cue } from "../timeline";
import { kicker } from "../script";

const X0 = 50;
const W = 900;
const COLS = 12;
const ROWS = 3;

/** Sell outright: the tax slice leaves, the rest becomes many small holdings. */
export const Sell: React.FC = () => {
  const frame = useCurrentFrame();
  const c1 = cue("sell", 1);
  const bar = prog(frame, 0.2, 0.8, easeOut);
  const cut = prog(frame, 1.6, 2.6);
  const math = pop(frame, 2.4);
  const spread = prog(frame, c1 + 0.1, c1 + 1.3);
  const wTax = W * K.taxShare;
  const wKeep = W - wTax;
  const cellW = wKeep / COLS;
  return (
    <Stage kicker={kicker(1)} title={<>Sell outright. <Highlight at={2.6}>Pay the tax.</Highlight></>}>
      {/* what is kept: one bar that breaks into many holdings */}
      <g opacity={1 - spread}>
        <g filter="url(#cut)">
          <rect x={X0} y={110} width={wKeep * bar} height={130} fill={C.navy} />
        </g>
      </g>
      {Array.from({ length: COLS * ROWS }, (_, i) => {
        const col = i % COLS;
        const row = Math.floor(i / COLS);
        const y = lerp(110, 160 + row * 74, spread);
        const h = lerp(130 / ROWS, 62, spread);
        return (
          <g key={i} opacity={spread}>
            <rect
              x={X0 + col * cellW + 4 * spread}
              y={y}
              width={cellW - 8 * spread}
              height={h}
              fill={[C.navy, C.navySoft, C.navy, C.paperDark][(col + row * 2) % 4]}
              stroke={C.ink}
              strokeWidth={2 * spread}
            />
          </g>
        );
      })}
      {/* the tax slice */}
      <g transform={`translate(${cut * 0} ${cut * 250}) rotate(${cut * 3} ${X0 + wKeep} 110)`} opacity={bar}>
        <g filter="url(#cut)">
          <rect x={X0 + wKeep} y={110} width={wTax} height={130} fill={cut > 0.05 ? C.red : C.navy} />
        </g>
        <g opacity={cut}>
          <T x={X0 + wKeep + wTax / 2} y={170} size={40} weight={800} anchor="middle" head fill={C.white}>~{D.taxShort}</T>
          <T x={X0 + wKeep + wTax / 2} y={206} size={24} weight={700} anchor="middle" fill={C.white}>tax</T>
        </g>
      </g>
      <g opacity={bar * (1 - spread)}>
        <T x={X0 + 24} y={190} size={44} weight={800} head fill={C.white}>{D.positionShort} sold</T>
      </g>

      {/* the arithmetic */}
      <g opacity={math} transform={`translate(50 ${lerp(300, 540, spread)})`}>
        <g filter="url(#cutSoft)">
          <rect width={640} height={96} fill={C.white} />
        </g>
        <T x={24} y={62} size={40} weight={800} head>
          {D.gainShort} × {D.taxRate} ≈ {D.taxShort}
        </T>
      </g>

      <g opacity={spread}>
        <T x={X0} y={136} size={27} weight={700} fill={C.inkSoft} letterSpacing="0.12em">
          ~{D.afterTaxShort} LEFT, ACROSS MANY HOLDINGS
        </T>
        <g transform="translate(50 420)">
          <rect x={0} y={0} width={320} height={52} fill={C.ink} />
          <T x={160} y={35} size={26} weight={800} anchor="middle" head fill={C.highlight}>simple and final</T>
          <rect x={340} y={0} width={340} height={52} fill={C.red} />
          <T x={510} y={35} size={26} weight={800} anchor="middle" head fill={C.white}>tax paid now</T>
        </g>
      </g>
    </Stage>
  );
};
