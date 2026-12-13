import React from "react";
import { useCurrentFrame } from "remotion";
import { pop, prog, easeOut, lerp } from "../../anim";
import { Highlight } from "../../components/Highlight";
import { Stage, T } from "../../components/Stage";
import { C } from "../../theme";
import { cue } from "../timeline";
import { kicker } from "../script";

const YEARS = 3;
const SLICE = 62; // height of stock sold each year (illustrative)
const BLOCK_H = 330;

/**
 * Long-short: the concentrated shares back an overlay of long and short
 * positions. Losses realized there are paired with gains on shares sold.
 * Shapes only: no amounts, because none of this is predictable.
 */
export const LongShort: React.FC = () => {
  const frame = useCurrentFrame();
  const c1 = cue("longShort", 1);
  const shares = pop(frame, 0.2);
  const overlay = pop(frame, 1.6);
  const tray = pop(frame, 3.4);
  const risk = pop(frame, c1 + 4.2);
  // each "year": a loss chip drops into the tray, a slice of stock is sold against it
  const yr = (i: number) => prog(frame, c1 + 0.3 + i * 1.3, c1 + 1.3 + i * 1.3, easeOut);
  const sold = [0, 1, 2].reduce((a, i) => a + yr(i), 0);
  return (
    <Stage kicker={kicker(4)} title={<>Long-short: <Highlight at={3.6}>harvest losses,</Highlight> sell down.</>}>
      {/* concentrated shares, shrinking as slices are sold */}
      <g opacity={shares}>
        <T x={170} y={96} size={25} weight={700} anchor="middle" fill={C.inkSoft} letterSpacing="0.1em">THE STOCK</T>
        <g filter="url(#cut)">
          <rect x={50} y={120 + sold * SLICE} width={240} height={BLOCK_H - sold * SLICE} fill={C.navy} />
        </g>
        {[0, 1, 2].map((i) => (
          <rect key={i} x={50} y={120 + i * SLICE} width={240} height={SLICE} fill="none" stroke={C.ink} strokeWidth={3} strokeDasharray="8 8" opacity={yr(i)} />
        ))}
        {[0, 1, 2].map((i) => (
          <T key={i} x={170} y={120 + i * SLICE + 40} size={24} weight={700} anchor="middle" fill={C.inkSoft} opacity={yr(i)}>
            sold, year {i + 1}
          </T>
        ))}
        <T x={170} y={410} size={25} weight={700} anchor="middle" fill={C.white}>backs the overlay</T>
      </g>

      {/* the overlay: long positions and short positions */}
      <g opacity={overlay}>
        <T x={520} y={96} size={25} weight={700} anchor="middle" fill={C.inkSoft} letterSpacing="0.1em">LONG + SHORT PORTFOLIO</T>
        <line x1={298} y1={280} x2={356} y2={280} stroke={C.ink} strokeWidth={6} strokeLinecap="round" strokeDasharray="2 12" />
        {Array.from({ length: 30 }, (_, i) => {
          const col = i % 6;
          const row = Math.floor(i / 6);
          const long = row < 3;
          const p = pop(frame, 1.7 + (col + row) * 0.06);
          return (
            <g key={i} opacity={p}>
              <rect
                x={372 + col * 50}
                y={120 + row * 62 + (long ? 0 : 20)}
                width={42}
                height={50}
                fill={long ? [C.navy, C.navySoft][(col + row) % 2] : C.white}
                stroke={C.ink}
                strokeWidth={long ? 0 : 3}
              />
            </g>
          );
        })}
        <T x={690} y={210} size={24} weight={800} head>long</T>
        <T x={690} y={390} size={24} weight={800} head>short</T>
      </g>

      {/* realized losses, used against gains on the shares sold */}
      <g opacity={tray}>
        <T x={850} y={96} size={25} weight={700} anchor="middle" fill={C.inkSoft} letterSpacing="0.1em">LOSSES</T>
        <g filter="url(#cutSoft)">
          <path d="M760 400 h180 l-12 50 h-156 z" fill={C.ink} />
        </g>
        <T x={850} y={434} size={21} weight={800} anchor="middle" head fill={C.highlight}>realized</T>
        {[0, 1, 2].map((i) => {
          const d = yr(i);
          return (
            <g key={i} opacity={d > 0 ? 1 : 0} transform={`translate(${lerp(640, 850, d)} ${lerp(250, 372 - i * 62, d)})`}>
              <rect x={-70} y={-26} width={140} height={52} fill={C.white} stroke={C.ink} strokeWidth={3} />
              <T x={0} y={10} size={25} weight={800} anchor="middle" head>− loss</T>
            </g>
          );
        })}
      </g>

      {/* the pairing, and the caution */}
      <g opacity={pop(frame, c1 + 0.2)} transform="translate(50 500)">
        <g filter="url(#cutSoft)">
          <rect width={900} height={80} fill={C.white} />
        </g>
        <T x={450} y={52} size={31} weight={800} anchor="middle" head>
          a loss here offsets a gain on stock sold there
        </T>
      </g>
      <g opacity={risk} transform={`translate(500 ${640}) scale(${0.8 + 0.2 * risk})`}>
        <rect x={-440} y={-34} width={880} height={60} fill={C.ink} transform="rotate(-0.6)" />
        <T x={0} y={6} size={27} weight={800} anchor="middle" head fill={C.highlight}>
          leverage + short positions · losses are not assured
        </T>
      </g>
    </Stage>
  );
};
