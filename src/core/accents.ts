/**
 * Accents are the small motions an icon plays on hover, focus, `active` or
 * `loop`. They are deliberately quiet: travel of 1.5–2 grid units, rotations
 * under 15°, and every one returns to rest so nothing jumps when it ends.
 *
 * Transforms run in the icon's 24-unit grid, so the motion scales with size.
 */
export interface AccentSpec {
  /** Keyframe stops: offset (0–100) → CSS declarations. */
  frames: Record<number, string>;
  /** transform-origin relative to the moving strokes. Default centre. */
  origin?: string;
  /** Rotate around the icon's centre (the 24 × 24 grid) instead of the moving strokes' own box. */
  box?: "view-box";
  /** How `loop` repeats it. `pause` (default): play, then rest. `continuous`: run without a break. */
  loop?: "pause" | "continuous";
}

const t = (transform: string) => `transform:${transform}`;

export const ACCENTS = {
  "nudge-right": { frames: { 0: t("translate(0,0)"), 40: t("translate(2px,0)"), 100: t("translate(0,0)") } },
  "nudge-left": { frames: { 0: t("translate(0,0)"), 40: t("translate(-2px,0)"), 100: t("translate(0,0)") } },
  "nudge-up": { frames: { 0: t("translate(0,0)"), 40: t("translate(0,-2px)"), 100: t("translate(0,0)") } },
  "nudge-down": { frames: { 0: t("translate(0,0)"), 40: t("translate(0,2px)"), 100: t("translate(0,0)") } },
  "nudge-up-right": {
    frames: { 0: t("translate(0,0)"), 40: t("translate(1.5px,-1.5px)"), 100: t("translate(0,0)") },
  },
  "nudge-up-left": {
    frames: { 0: t("translate(0,0)"), 40: t("translate(-1.5px,-1.5px)"), 100: t("translate(0,0)") },
  },
  "nudge-down-right": {
    frames: { 0: t("translate(0,0)"), 40: t("translate(1.5px,1.5px)"), 100: t("translate(0,0)") },
  },
  "nudge-down-left": {
    frames: { 0: t("translate(0,0)"), 40: t("translate(-1.5px,1.5px)"), 100: t("translate(0,0)") },
  },
  /** Gauge needle: sweeps from its base, overshoots a little and settles. */
  needle: {
    origin: "0% 100%",
    frames: { 0: t("rotate(0deg)"), 35: t("rotate(-24deg)"), 70: t("rotate(6deg)"), 100: t("rotate(0deg)") },
  },
  /** Clock or timer hand: one turn around its base. */
  hand: { origin: "50% 100%", loop: "continuous", frames: { 0: t("rotate(0deg)"), 100: t("rotate(360deg)") } },
  /** Half turn around the icon centre, for shapes that look the same upside down (hourglass). */
  flip: { box: "view-box", frames: { 0: t("rotate(0deg)"), 100: t("rotate(180deg)") } },
  /** A coin turning on its edge. */
  "flip-x": { frames: { 0: t("scaleX(1)"), 45: t("scaleX(-1)"), 100: t("scaleX(1)") } },
  /** A ball: one soft hop with a small rebound. */
  bounce: {
    frames: {
      0: t("translate(0,0)"),
      35: t("translate(0,-2.5px)"),
      62: t("translate(0,0)"),
      78: t("translate(0,-0.8px)"),
      100: t("translate(0,0)"),
    },
  },
  /** One sixth turn around the icon centre, for 6-fold shapes (snowflake). */
  flake: { box: "view-box", frames: { 0: t("rotate(0deg)"), 100: t("rotate(60deg)") } },
  /** Pendulum from the top edge, settling in three shrinking beats. */
  swing: {
    origin: "50% 0%",
    frames: {
      0: t("rotate(0deg)"),
      22: t("rotate(11deg)"),
      48: t("rotate(-7deg)"),
      72: t("rotate(3deg)"),
      100: t("rotate(0deg)"),
    },
  },
  /** Quarter turn. Used on symmetric shapes (plus, x) so the end pose matches the start. */
  turn: { frames: { 0: t("rotate(0deg)"), 100: t("rotate(90deg)") } },
  spin: { loop: "continuous", box: "view-box", frames: { 0: t("rotate(0deg)"), 100: t("rotate(360deg)") } },
  /** One eighth turn around the icon centre, for 8-fold shapes (gear, sun) so the end pose matches the start. */
  cog: { box: "view-box", frames: { 0: t("rotate(0deg)"), 100: t("rotate(45deg)") } },
  /** Small decaying rotation, like something being rung or tapped. */
  wiggle: {
    frames: {
      0: t("rotate(0deg)"),
      15: t("rotate(-7deg)"),
      35: t("rotate(6deg)"),
      55: t("rotate(-3deg)"),
      75: t("rotate(1.5deg)"),
      100: t("rotate(0deg)"),
    },
  },
  tilt: { frames: { 0: t("rotate(0deg)"), 40: t("rotate(-12deg)"), 100: t("rotate(0deg)") } },
  /** Soft double beat. */
  beat: {
    frames: { 0: t("scale(1)"), 22: t("scale(1.12)"), 42: t("scale(0.98)"), 62: t("scale(1.06)"), 100: t("scale(1)") },
  },
  pop: {
    frames: {
      0: t("scale(1) rotate(0deg)"),
      35: t("scale(1.12) rotate(-8deg)"),
      70: t("scale(0.98) rotate(2deg)"),
      100: t("scale(1) rotate(0deg)"),
    },
  },
  pulse: { frames: { 0: t("scale(1)"), 40: t("scale(1.14)"), 100: t("scale(1)") } },
  lift: { frames: { 0: t("translate(0,0)"), 40: t("translate(0,-1.5px)"), 100: t("translate(0,0)") } },
  /** Lid that tips open from its left hinge. */
  lid: {
    origin: "0% 100%",
    frames: { 0: t("translate(0,0) rotate(0deg)"), 40: t("translate(0,-1.5px) rotate(-10deg)"), 100: t("translate(0,0) rotate(0deg)") },
  },
  blink: { frames: { 0: t("scaleY(1)"), 30: t("scaleY(0.1)"), 60: t("scaleY(1)"), 100: t("scaleY(1)") } },
  /** Strokes draw themselves in again. */
  redraw: { frames: {} },
  none: { frames: {} },
} satisfies Record<string, AccentSpec>;

export type AccentName = keyof typeof ACCENTS;

export const ACCENT_NAMES = /* @__PURE__ */ Object.keys(ACCENTS) as AccentName[];
