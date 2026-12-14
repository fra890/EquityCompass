import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { Captions } from "../components/Captions";
import { FooterDisclosure, FOOTER_LIFT } from "../components/FooterDisclosure";
import { Grain, PaperBackground } from "../components/Paper";
import { MusicBed, SceneWrap } from "../components/SceneWrap";
import { Disclosure } from "../scenes/Disclosure";
import { EndCard } from "../scenes/EndCard";
import { Borrow } from "./scenes/Borrow";
import { Collar } from "./scenes/Collar";
import { Compare } from "./scenes/Compare";
import { Hook } from "./scenes/Hook";
import { LongShort } from "./scenes/LongShort";
import { Principle } from "./scenes/Principle";
import { Problem } from "./scenes/Problem";
import { Sell } from "./scenes/Sell";
import { DISCLOSURE_FIRM_LINE, DISCLOSURE_TEXT, FOOTER_DISCLOSURE, TAGLINE } from "./script";
import { LINES, SCENES, SCENE_TIMING, TOTAL_FRAMES, type SceneId } from "./timeline";

const SCENE_COMPONENTS: Record<SceneId, React.FC> = {
  hook: Hook,
  problem: Problem,
  sell: Sell,
  collar: Collar,
  borrow: Borrow,
  longShort: LongShort,
  compare: Compare,
  principle: Principle,
  disclosure: () => <Disclosure text={DISCLOSURE_TEXT} firmLine={DISCLOSURE_FIRM_LINE} />,
  // The Tidemark logo card is the last thing on screen.
  endcard: () => <EndCard tagline={TAGLINE} />,
};

export type ConcentrationProps = {
  /** Soft ambient music bed. On by default; --props='{"music":false}' for a silent cut. */
  music: boolean;
  musicVolume: number;
};

export const ConcentrationVideo: React.FC<ConcentrationProps> = ({ music, musicVolume }) => (
  <AbsoluteFill>
    <PaperBackground />
    {SCENES.map(({ id }, i) => {
      const Scene = SCENE_COMPONENTS[id];
      const { from, duration } = SCENE_TIMING[id];
      const last = i === SCENES.length - 1;
      return (
        <Sequence key={id} name={id} from={from} durationInFrames={duration}>
          {/* the final card holds to the last frame instead of fading out */}
          <SceneWrap duration={last ? duration + 30 : duration}>
            <Scene />
          </SceneWrap>
          <Captions lines={LINES[id]} lift={FOOTER_LIFT} />
          {/* the full disclosure card needs no footer of its own */}
          {id === "disclosure" ? null : <FooterDisclosure text={FOOTER_DISCLOSURE} tone={id === "endcard" ? "light" : "dark"} />}
        </Sequence>
      );
    })}
    <Grain />
    {music ? <MusicBed volume={musicVolume} totalFrames={TOTAL_FRAMES} /> : null}
  </AbsoluteFill>
);
