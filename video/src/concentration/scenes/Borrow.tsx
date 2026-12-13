import React from "react";
import { useCurrentFrame } from "remotion";
import { pop, prog, easeOut, lerp } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { Stage, T } from "../../components/Stage";
import { C } from "../../theme";
import { D } from "../model";
import { cue } from "../timeline";
import { kicker } from "../script";

/** Borrow against the position with a box spread: cash out, shares stay as collateral. */
export const Borrow: React.FC = () => {
  const frame = useCurrentFrame();
  const c1 = cue("borrow", 1);
  const shares = pop(frame, 0.2);
  const loan = pop(frame, 1.6);
  const fall = prog(frame, c1 + 1.6, c1 + 3.2);
  const risk = pop(frame, c1 + 0.2);
  const call = pop(frame, c1 + 3.0, 12);
  return (
    <Stage kicker={kicker(3)} title={<>Borrow against it. <Highlight at={2.0}>Don't sell.</Highlight></>}>
      {/* the shares stay put, pledged */}
      <g opacity={shares} transform={`translate(190 ${250 + (1 - shares) * 20})`}>
        <g filter="url(#cut)">
          <rect x={-150} y={-150} width={300} height={300} fill={C.navy} />
        </g>
        <T x={0} y={-28} size={54} weight={800} anchor="middle" head fill={C.white}>{D.positionShort}</T>
        <T x={0} y={14} size={27} weight={600} anchor="middle" fill={C.white}>of shares</T>
        <rect x={-150} y={96} width={300} height={54} fill={C.ink} />
        <T x={0} y={132} size={25} weight={800} anchor="middle" head fill={C.highlight}>stay, as collateral</T>
      </g>

      {/* the box spread: an options trade that behaves like a loan */}
      <g opacity={loan} transform={`translate(520 250) scale(${0.8 + 0.2 * loan})`}>
        <g filter="url(#cut)">
          <rect x={-120} y={-120} width={240} height={240} fill={C.white} />
        </g>
        <rect x={-120} y={-120} width={240} height={240} fill="none" stroke={C.red} strokeWidth={6} />
        {[-1, 1].map((sx) =>
          [-1, 1].map((sy) => <rect key={`${sx}${sy}`} x={sx * 60 - 44} y={sy * 44 - 24 - 26} width={88} height={48} fill={C.paperDark} stroke={C.ink} strokeWidth={2} />),
        )}
        <T x={0} y={82} size={25} weight={800} anchor="middle" head fill={C.red}>BOX SPREAD</T>
        <T x={0} y={108} size={20} weight={700} anchor="middle" fill={C.red}>four options = a loan</T>
      </g>
      <g opacity={loan}>
        <line x1={346} y1={250} x2={392} y2={250} stroke={C.ink} strokeWidth={6} strokeLinecap="round" strokeDasharray="2 12" />
        <line x1={648} y1={250} x2={700} y2={250} stroke={C.ink} strokeWidth={7} strokeLinecap="round" />
        <polyline points="686,232 706,250 686,268" fill="none" stroke={C.ink} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
      </g>

      {/* cash comes out */}
      {[0, 1, 2, 3, 4].map((i) => {
        const d = prog(frame, 2.4 + i * 0.25, 3.0 + i * 0.25, easeOut);
        return (
          <g key={i} opacity={d > 0 ? 1 : 0} transform={`translate(${lerp(640, 800 + (i % 2) * 70, d)} ${lerp(250, 300 - Math.floor(i / 2) * 56, d)})`}>
            <ellipse rx={46} ry={26} fill={C.highlight} stroke={C.ink} strokeWidth={4} />
            <T x={0} y={11} size={30} weight={800} anchor="middle" head>$</T>
          </g>
        );
      })}
      <g opacity={pop(frame, 3.2)}>
        <T x={835} y={376} size={27} weight={800} anchor="middle" head>cash, no sale</T>
      </g>

      {/* the catch: a falling stock and a due date */}
      <g opacity={risk} transform={`translate(0 ${(1 - risk) * 16})`}>
        <g filter="url(#cut)">
          <rect x={40} y={440} width={920} height={230} fill={C.white} />
        </g>
        <rect x={40} y={440} width={16} height={230} fill={C.red} />
        <T x={90} y={494} size={25} weight={700} fill={C.inkSoft} letterSpacing="0.12em">WHAT CAN GO WRONG</T>
        <T x={90} y={556} size={34} weight={800} head>The loan comes due.</T>
        <T x={90} y={604} size={34} weight={800} head>A falling stock can</T>
        <T x={90} y={644} size={34} weight={800} head>force a sale.</T>
        {/* stock falls through the margin line */}
        <line x1={560} y1={590} x2={930} y2={590} stroke={C.red} strokeWidth={5} strokeDasharray="10 9" />
        <T x={930} y={624} size={22} weight={800} anchor="end" fill={C.red}>margin line</T>
        <clipPath id="fallLine">
          <rect x={556} y={450} width={380 * fall} height={220} />
        </clipPath>
        <path d="M560 500 C620 490 650 520 700 512 S790 560 840 600 S900 640 930 648" fill="none" stroke={C.ink} strokeWidth={7} strokeLinecap="round" clipPath="url(#fallLine)" />
        <g opacity={call} transform={`translate(790 500) rotate(-5) scale(${call > 0 ? 1.9 - 0.9 * call : 0})`}>
          <rect x={-120} y={-30} width={240} height={60} fill={C.red} />
          <T x={0} y={11} size={30} weight={800} anchor="middle" head fill={C.white}>MARGIN CALL</T>
        </g>
      </g>
    </Stage>
  );
};
