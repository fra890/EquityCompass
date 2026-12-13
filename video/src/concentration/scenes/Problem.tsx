import React from "react";
import { useCurrentFrame } from "remotion";
import { pop, prog, easeOut } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { Stage, T } from "../../components/Stage";
import { C } from "../../theme";
import { D, K } from "../model";
import { cue } from "../timeline";

const X0 = 50;
const W = 900;

/** The position as cost plus untaxed gain, then the two uncomfortable choices. */
export const Problem: React.FC = () => {
  const frame = useCurrentFrame();
  const c1 = cue("problem", 1);
  const basis = prog(frame, 0.3, 0.9, easeOut);
  const gain = prog(frame, 1.0, 2.4, easeOut);
  const wb = W * K.basisShare;
  const left = pop(frame, c1 + 0.1);
  const right = pop(frame, c1 + 1.4);
  return (
    <Stage kicker="Hypothetical client" title={<>Mostly <Highlight at={2.2}>untaxed gain.</Highlight></>}>
      <T x={X0} y={96} size={27} weight={700} fill={C.inkSoft} letterSpacing="0.12em" opacity={basis}>
        ONE STOCK, WORTH {D.positionShort}
      </T>
      <g filter="url(#cut)">
        <rect x={X0} y={120} width={wb * basis} height={130} fill={C.paperDark} />
        <rect x={X0 + wb} y={120} width={(W - wb) * gain} height={130} fill={C.highlight} />
      </g>
      <g opacity={basis}>
        <T x={X0 + 4} y={292} size={34} weight={800} head>{D.basisShort}</T>
        <T x={X0 + 4} y={324} size={24} fill={C.inkSoft}>what it cost</T>
      </g>
      <g opacity={gain}>
        <T x={X0 + wb + 30} y={202} size={62} weight={800} head>{D.gainShort} gain</T>
        <T x={X0 + W} y={292} size={26} weight={700} anchor="end" fill={C.ink}>not taxed until sold</T>
      </g>

      {/* the two choices */}
      <g opacity={left} transform={`translate(50 ${400 + (1 - left) * 18})`}>
        <g filter="url(#cut)">
          <rect width={430} height={250} fill={C.white} />
        </g>
        <rect width={430} height={14} fill={C.red} />
        <T x={30} y={84} size={54} weight={800} head>Sell</T>
        <T x={30} y={134} size={28} weight={600}>and the gain is taxed.</T>
        <rect x={30} y={170} width={370} height={48} fill={C.red} />
        <T x={215} y={203} size={26} weight={800} anchor="middle" head fill={C.white}>tax on {D.gainShort}</T>
      </g>
      <g opacity={right} transform={`translate(520 ${400 + (1 - right) * 18})`}>
        <g filter="url(#cut)">
          <rect width={430} height={250} fill={C.white} />
        </g>
        <rect width={430} height={14} fill={C.navy} />
        <T x={30} y={84} size={54} weight={800} head>Hold</T>
        <T x={30} y={134} size={28} weight={600}>and one company</T>
        <T x={30} y={170} size={28} weight={600}>decides the outcome.</T>
        <path d="M30 228 C110 200 150 232 210 212 S330 236 400 196" fill="none" stroke={C.navy} strokeWidth={6} strokeLinecap="round" strokeDasharray="12 10" />
      </g>
    </Stage>
  );
};
