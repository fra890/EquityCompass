import React from "react";
import { useCurrentFrame } from "remotion";
import { pop, prog, easeOut } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { Stage, T } from "../../components/Stage";
import { C } from "../../theme";
import { CASE, D } from "../model";
import { cue } from "../timeline";
import { kicker } from "../script";

const X0 = 90;
const X1 = 900;
const Y_MID = 380; // today's value
const PX_PER_PCT = 9; // vertical scale
const yAt = (pctMove: number) => Y_MID - pctMove * 100 * PX_PER_PCT;
const Y_CAP = yAt(CASE.collarCap);
const Y_FLOOR = yAt(CASE.collarFloor);

// An illustrative path for the stock: runs above the cap, then below the floor.
const MOVES = [0, 0.05, 0.12, 0.22, 0.27, 0.18, 0.06, -0.06, -0.17, -0.22, -0.12, -0.03, 0.04];
const pts = MOVES.map((m, i) => [X0 + (i / (MOVES.length - 1)) * (X1 - X0), yAt(m)] as const);
const path = pts.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");

/** A collar: the stock can move, but the outcome stays between a floor and a cap. */
export const Collar: React.FC = () => {
  const frame = useCurrentFrame();
  const c1 = cue("collar", 1);
  const axes = prog(frame, 0.2, 0.8, easeOut);
  const floor = pop(frame, 1.2);
  const cap = pop(frame, 2.6);
  const draw = prog(frame, 3.2, c1 + 1.5);
  const band = prog(frame, 2.8, 3.4, easeOut);
  const tags = pop(frame, c1 + 0.3);
  return (
    <Stage kicker={kicker(2)} title={<>A collar: <Highlight at={2.8}>a floor and a cap.</Highlight></>}>
      <g opacity={axes}>
        <line x1={X0} y1={640} x2={X1 + 20} y2={640} stroke={C.ink} strokeWidth={4} strokeLinecap="round" />
        <T x={X1 + 20} y={684} size={24} weight={700} anchor="end" fill={C.inkSoft}>until the options expire →</T>
        <line x1={X0} y1={Y_MID} x2={X1} y2={Y_MID} stroke={C.ink} strokeWidth={2} strokeDasharray="3 10" />
        <T x={X1 + 10} y={Y_MID + 8} size={22} weight={700} fill={C.inkSoft}>today</T>
      </g>

      {/* the protected band */}
      <rect x={X0} y={Y_CAP} width={(X1 - X0) * band} height={Y_FLOOR - Y_CAP} fill={C.highlight} opacity={0.35} />

      {/* the stock's own path, dashed: where it would go without the collar */}
      <clipPath id="collarDraw">
        <rect x={X0} y={0} width={(X1 - X0) * draw} height={720} />
      </clipPath>
      <g clipPath="url(#collarDraw)">
        <path d={path} fill="none" stroke={C.inkSoft} strokeWidth={5} strokeDasharray="10 10" strokeLinejoin="round" />
        {/* the collared outcome: same path, clipped to the band */}
        <clipPath id="collarBand">
          <rect x={X0} y={Y_CAP} width={X1 - X0} height={Y_FLOOR - Y_CAP} />
        </clipPath>
        <path d={path} fill="none" stroke={C.navy} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round" clipPath="url(#collarBand)" />
      </g>

      {/* cap: the call that was sold */}
      <g opacity={cap}>
        <line x1={X0} y1={Y_CAP} x2={X1} y2={Y_CAP} stroke={C.ink} strokeWidth={6} />
        <rect x={X1 - 300} y={Y_CAP - 58} width={300} height={50} fill={C.ink} />
        <T x={X1 - 150} y={Y_CAP - 24} size={26} weight={800} anchor="middle" head fill={C.highlight}>cap · call sold</T>
        <T x={X0 + 6} y={Y_CAP - 14} size={30} weight={800} head>{D.cap}</T>
      </g>
      {/* floor: the put that was bought */}
      <g opacity={floor}>
        <line x1={X0} y1={Y_FLOOR} x2={X1} y2={Y_FLOOR} stroke={C.ink} strokeWidth={6} />
        <rect x={X1 - 330} y={Y_FLOOR + 8} width={330} height={50} fill={C.ink} />
        <T x={X1 - 165} y={Y_FLOOR + 42} size={26} weight={800} anchor="middle" head fill={C.highlight}>floor · put bought</T>
        <T x={X0 + 6} y={Y_FLOOR + 40} size={30} weight={800} head>{D.floor}</T>
      </g>

      <g opacity={tags}>
        <T x={X1} y={Y_CAP - 74} size={24} weight={700} anchor="end" fill={C.inkSoft}>gains up here are given up</T>
        <T x={X0 + 30} y={606} size={24} weight={700} fill={C.inkSoft}>losses down here are covered</T>
      </g>
      <T x={X0} y={96} size={22} fill={C.inkSoft} opacity={axes}>levels are illustrative; real ones depend on option prices</T>
    </Stage>
  );
};
