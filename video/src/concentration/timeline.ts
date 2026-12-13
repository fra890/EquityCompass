/**
 * Pacing for the concentrated-stock explainer. No narration: each caption
 * stays up for a reading-speed estimate (CHARS_PER_SECOND) plus GAP. A scene
 * lasts as long as its captions plus LEAD and TAIL, or `min` seconds if that
 * is longer. Scene animations key off `cue(scene, lineIndex)`.
 */
import { buildTimeline, type Pacing } from "../lib/buildTimeline";
import { SCENE_IDS, SCRIPT, type SceneId } from "./script";

export type { SceneId };
export const FPS = 30;

export const LEAD = 0.2;
export const GAP = 0.2;
export const TAIL = 0.4;
export const CHARS_PER_SECOND = 21;

export const SCENE_PACING: Record<SceneId, Pacing> = {
  hook: { min: 6.5, extra: 0 },
  problem: { min: 8, extra: 0 },
  sell: { min: 9, extra: 0 },
  collar: { min: 10, extra: 0 },
  borrow: { min: 10, extra: 0 },
  longShort: { min: 11, extra: 0 },
  compare: { min: 7, extra: 0.6 },
  principle: { min: 4.8, extra: 0 },
  disclosure: { min: 7, extra: 0 }, // long text: hold well past 4s
  endcard: { min: 3.6, extra: 0 }, // logo is the last frame
};

const built = buildTimeline(SCENE_IDS, SCRIPT, SCENE_PACING, {
  fps: FPS,
  lead: LEAD,
  gap: GAP,
  tail: TAIL,
  charsPerSecond: CHARS_PER_SECOND,
});

export const f = built.f;
export const LINES = built.lines;
export const SCENE_TIMING = built.timing;
export const SCENES = built.scenes;
export const TOTAL_SECONDS = built.totalSeconds;
export const TOTAL_FRAMES = built.totalFrames;
export const cue = built.cue;
export const sceneSeconds = built.sceneSeconds;

/** Scene-relative second(s) for each scene's review still. */
export const STILL_AT: Record<SceneId, number[]> = Object.fromEntries(
  SCENE_IDS.map((id) => [id, [sceneSeconds(id) - 0.5]]),
) as Record<SceneId, number[]>;
STILL_AT.disclosure = [4];
STILL_AT.endcard = [3];
