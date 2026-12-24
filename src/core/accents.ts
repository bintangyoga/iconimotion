/**
 * Accents are the small motions an icon plays on hover, focus, tap, `active` or
 * `loop`. They are deliberately quiet: travel of 1.5–3 grid units, swings under
 * 15°, and every one returns to rest so nothing jumps when it ends.
 *
 * Transforms run in the icon's 24-unit grid, so the motion scales with size.
 */
export interface AccentSpec {
  /** Natural length in ms, long enough for each leg of the motion to read as smooth at 60 Hz. */
  ms: number;
  /** Keyframe stops: offset (0–100) → CSS declarations. */
  frames: Record<number, string>;
  /** Easing of each leg between two stops. Default: `SMOOTH`, slow at both ends so legs join without a jolt. */
  easing?: string;
  /** transform-origin relative to the moving strokes. Default centre. */
  origin?: string;
  /** Rotate around the icon's centre (the 24 × 24 grid) instead of the moving strokes' own box. */
  box?: "view-box";
  /** How `loop` repeats it. `pause` (default): play, then rest. `continuous`: run without a break. */
  loop?: "pause" | "continuous";
}

/** Sine in-out: speed is zero at every turning point, so a swing changes direction softly. */
export const SMOOTH = "cubic-bezier(0.37,0,0.63,1)";
/** For a single turn: eases away and lands gently. */
const TURN = "cubic-bezier(0.5,0,0.25,1)";
/** Gravity: slowing on the way up, gathering speed on the way down. */
const RISE = "animation-timing-function:cubic-bezier(0.2,0.6,0.4,1)";
const DROP = "animation-timing-function:cubic-bezier(0.6,0,0.8,0.4)";

// Every distance, angle and scale is multiplied by the icon's `amplitude`.
const A = "var(--_ima,1)";
const px = (v: number) => (v === 0 ? "0" : `calc(${v}px*${A})`);
const move = (x: number, y: number) => `transform:translate(${px(x)},${px(y)})`;
const rotate = (deg: number) => `transform:rotate(calc(${deg}deg*${A}))`;
const grow = (by: number) => `scale(calc(1 + ${by}*${A}))`;
const scale = (by: number) => `transform:${grow(by)}`;
const turn = (deg: number): AccentSpec["frames"] => ({
  0: "transform:rotate(0deg)",
  100: `transform:rotate(${deg}deg)`,
});
const nudge = (x: number, y: number): AccentSpec => ({
  ms: 560,
  frames: { 0: move(0, 0), 38: move(x, y), 100: move(0, 0) },
});

export const ACCENTS = {
  "nudge-right": nudge(2, 0),
  "nudge-left": nudge(-2, 0),
  "nudge-up": nudge(0, -2),
  "nudge-down": nudge(0, 2),
  "nudge-up-right": nudge(1.5, -1.5),
  "nudge-up-left": nudge(-1.5, -1.5),
  "nudge-down-right": nudge(1.5, 1.5),
  "nudge-down-left": nudge(-1.5, 1.5),
  /** Gauge needle: sweeps from its base, overshoots a little and settles. */
  needle: { ms: 950, origin: "0% 100%", frames: { 0: rotate(0), 34: rotate(-24), 68: rotate(6), 100: rotate(0) } },
  /** Clock or timer hand: one turn around its base. */
  hand: { ms: 1300, easing: TURN, origin: "50% 100%", loop: "continuous", frames: turn(360) },
  /** Half turn around the icon centre, for shapes that look the same upside down (hourglass). */
  flip: { ms: 850, easing: TURN, box: "view-box", frames: turn(180) },
  /** A coin turning on its edge. */
  "flip-x": { ms: 900, frames: { 0: "transform:scaleX(1)", 48: "transform:scaleX(-1)", 100: "transform:scaleX(1)" } },
  /** A ball: one soft hop with a small rebound. */
  bounce: {
    ms: 760,
    frames: {
      0: `${move(0, 0)};${RISE}`,
      32: `${move(0, -2.5)};${DROP}`,
      60: `${move(0, 0)};${RISE}`,
      79: `${move(0, -0.8)};${DROP}`,
      100: move(0, 0),
    },
  },
  /** One sixth turn around the icon centre, for 6-fold shapes (snowflake). */
  flake: { ms: 700, easing: TURN, box: "view-box", frames: turn(60) },
  /** Pendulum from the top edge, settling in shrinking beats. For things that hang. */
  swing: {
    ms: 1100,
    origin: "50% 0%",
    frames: { 0: rotate(0), 18: rotate(10), 42: rotate(-7), 64: rotate(4), 83: rotate(-1.5), 100: rotate(0) },
  },
  /** Leans from its foot, like a plant in the wind. For things that stand. */
  sway: {
    ms: 1300,
    origin: "50% 100%",
    frames: { 0: rotate(0), 22: rotate(6), 50: rotate(-5), 77: rotate(2), 100: rotate(0) },
  },
  /** Quarter turn. Used on symmetric shapes (plus, x) so the end pose matches the start. */
  turn: { ms: 600, easing: TURN, frames: turn(90) },
  spin: { ms: 1200, easing: TURN, loop: "continuous", box: "view-box", frames: turn(360) },
  /** One eighth turn around the icon centre, for 8-fold shapes (gear, sun) so the end pose matches the start. */
  cog: { ms: 700, easing: TURN, box: "view-box", frames: turn(45) },
  /** Small decaying rotation, like something being rung or tapped. */
  wiggle: {
    ms: 850,
    frames: { 0: rotate(0), 15: rotate(-7), 36: rotate(6), 57: rotate(-4), 77: rotate(2), 100: rotate(0) },
  },
  /** Small decaying side to side, like a head saying no or a phone buzzing. */
  shake: {
    ms: 600,
    frames: { 0: move(0, 0), 14: move(-1.2, 0), 34: move(1.2, 0), 54: move(-0.8, 0), 76: move(0.5, 0), 100: move(0, 0) },
  },
  tilt: { ms: 700, frames: { 0: rotate(0), 42: rotate(-12), 100: rotate(0) } },
  /** Soft double beat. */
  beat: { ms: 950, frames: { 0: scale(0), 20: scale(0.12), 40: scale(0), 60: scale(0.07), 100: scale(0) } },
  pop: {
    ms: 700,
    frames: {
      0: `transform:${grow(0)} rotate(0deg)`,
      40: `transform:${grow(0.12)} rotate(calc(-8deg*${A}))`,
      74: `transform:${grow(-0.02)} rotate(calc(2deg*${A}))`,
      100: `transform:${grow(0)} rotate(0deg)`,
    },
  },
  pulse: { ms: 650, frames: { 0: scale(0), 42: scale(0.14), 100: scale(0) } },
  /** Goes in and comes back, like a button. */
  press: { ms: 520, frames: { 0: scale(0), 40: scale(-0.12), 100: scale(0) } },
  lift: nudge(0, -1.5),
  /** Lid that tips open from its left hinge. */
  lid: {
    ms: 700,
    origin: "0% 100%",
    frames: {
      0: "transform:translate(0,0) rotate(0deg)",
      42: `transform:translate(0,${px(-1.5)}) rotate(calc(-10deg*${A}))`,
      100: "transform:translate(0,0) rotate(0deg)",
    },
  },
  /** A door or cover that swings open on its left edge. */
  open: {
    ms: 850,
    origin: "0% 50%",
    frames: { 0: "transform:scaleX(1)", 42: `transform:scaleX(calc(1 - 0.3*${A}))`, 100: "transform:scaleX(1)" },
  },
  blink: { ms: 460, frames: { 0: "transform:scaleY(1)", 45: "transform:scaleY(0.1)", 100: "transform:scaleY(1)" } },
  /** Drops away and comes back from above. For rain, drips, things that pour. */
  fall: {
    ms: 1000,
    frames: {
      0: `${move(0, 0)};opacity:1`,
      45: `${move(0, 3)};opacity:0`,
      46: `${move(0, -2.5)};opacity:0`,
      100: `${move(0, 0)};opacity:1`,
    },
  },
  /** Drifts up and comes back from below. For steam, smoke, bubbles. */
  rise: {
    ms: 1100,
    frames: {
      0: `${move(0, 0)};opacity:1`,
      45: `${move(0, -3)};opacity:0`,
      46: `${move(0, 2.5)};opacity:0`,
      100: `${move(0, 0)};opacity:1`,
    },
  },
  /** Dims and lights up again. For lamps, rays, signals. */
  glow: { ms: 1000, frames: { 0: "opacity:1", 45: "opacity:0.25", 100: "opacity:1" } },
  /** Strokes wipe away and draw themselves in again. */
  redraw: { ms: 900, easing: "cubic-bezier(0.45,0,0.35,1)", frames: {} },
  none: { ms: 0, frames: {} },
} satisfies Record<string, AccentSpec>;

export type AccentName = keyof typeof ACCENTS;

export const ACCENT_NAMES = /* @__PURE__ */ Object.keys(ACCENTS) as AccentName[];
