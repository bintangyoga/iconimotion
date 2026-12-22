import type * as React from "react";
import type { AccentName } from "./core/accents";

/** When an icon animates. Combine several with an array, e.g. `["mount", "hover"]`. */
export type Trigger =
  /**
   * Accent plays when the pointer enters the icon or an interactive parent (button, link,
   * `[data-im-group]`), and on tap on touch screens. It always finishes, also when the pointer leaves.
   */
  | "hover"
  /** Accent plays when the icon, or an interactive parent, gets keyboard focus. */
  | "focus"
  /** Entrance (draw / fade) plays once when the icon mounts. Works with SSR. */
  | "mount"
  /** Entrance plays when the icon scrolls into view. */
  | "inView"
  /** Accent repeats with a calm pause between beats. `loader` spins continuously. */
  | "loop"
  /** Static icon. */
  | "none";

/** How the icon appears when an entrance trigger (`mount`, `inView`) fires. */
export type Entrance = "draw" | "fade" | "none";

/**
 * Visual style.
 * - `outline`: strokes only (default).
 * - `duotone`: strokes over a soft tint of the main shapes (`secondaryColor`, `secondaryOpacity`).
 * - `filled`: solid shapes; details inside them become cut-outs, so any background shows through.
 */
export type Variant = "outline" | "duotone" | "filled";

/** Named easing curves. Any CSS easing string (e.g. `cubic-bezier(...)`, `ease-out`) also works. */
export type EasingPreset = "elegant" | "smooth" | "snappy" | "linear";

export type ReducedMotion =
  /** Follow the visitor's `prefers-reduced-motion` setting (default). */
  | "user"
  /** Always use the reduced version: opacity only, no movement. */
  | "always"
  /** Ignore the setting. Only use this when motion is essential. */
  | "never";

/** A duration or delay: a number is milliseconds, a string is any CSS time (`"0.4s"`). */
export type Time = number | string;

/** Visual and motion options. Every one can be set per icon, on a provider, or with a CSS variable. */
export interface IconOptions {
  /** Width and height. A number is pixels; any CSS length works (`"1em"`). CSS: `--im-size`. Default 24. */
  size?: number | string;
  /** Stroke colour. CSS: `--im-color`. Default `currentColor`. */
  color?: string;
  /** Stroke width in a 24-unit grid. CSS: `--im-stroke-width`. Default 1.75. */
  strokeWidth?: number | string;
  /** Keep the stroke the same on-screen thickness at any size (uses `vector-effect`). */
  absoluteStrokeWidth?: boolean;
  /** CSS: `--im-linecap`. Default `round`. */
  strokeLinecap?: "round" | "butt" | "square";
  /** CSS: `--im-linejoin`. Default `round`. */
  strokeLinejoin?: "round" | "miter" | "bevel";
  /** Fill for shapes that support it (heart, star, sparkle). CSS: `--im-fill`. Default `none`. */
  fill?: string;
  /** `outline` (default), `duotone` or `filled`. */
  variant?: Variant;
  /** Tint colour for `duotone`. CSS: `--im-secondary`. Default: the icon colour. */
  secondaryColor?: string;
  /** Tint opacity for `duotone`, 0–1. CSS: `--im-secondary-opacity`. Default 0.2. */
  secondaryOpacity?: number | string;
  /** When to animate. Default `["hover", "focus"]`. */
  trigger?: Trigger | Trigger[];
  /** Entrance style for `mount` / `inView`. Default `draw`. */
  entrance?: Entrance;
  /** Override the icon's own accent (the micro-motion on hover / focus / active / loop). */
  accent?: AccentName;
  /** Entrance duration. CSS: `--im-duration`. Default 450ms. */
  duration?: Time;
  /** Accent duration. CSS: `--im-accent-duration`. Default: tuned per accent, from 460ms (`blink`) to 1300ms (`sway`). */
  accentDuration?: Time;
  /** Delay before the entrance. CSS: `--im-delay`. Default 0. */
  delay?: Time;
  /** Delay between strokes while drawing. CSS: `--im-stagger`. Default 70ms. */
  stagger?: Time;
  /** Entrance easing: a preset or any CSS easing. CSS: `--im-easing`. Default `elegant`. Accents have their own curves. */
  easing?: EasingPreset | (string & {});
  /** Default `user`. */
  reducedMotion?: ReducedMotion;
  /** For `inView`: play only the first time (default true). */
  once?: boolean;
}

export interface IconProps
  extends IconOptions,
    Omit<React.SVGProps<SVGSVGElement>, keyof IconOptions | "ref" | "children"> {
  /** Plays the accent while `true`. Use it for states such as "copied" or "has notifications". */
  active?: boolean;
  /** Accessible name. Without it the icon is decorative (`aria-hidden`). */
  title?: string;
  children?: React.ReactNode;
}

export type IconComponent = React.ForwardRefExoticComponent<
  IconProps & React.RefAttributes<SVGSVGElement>
> & { iconName: string; category: string | undefined; accent: AccentName };

/** One stroke of an icon, drawn on a 24 × 24 grid. */
export interface IconNode {
  /** SVG path data. Use paths only (no circle / rect) so every stroke can be drawn in. */
  d: string;
  /**
   * This stroke moves with the accent. If no node sets it, the whole icon moves. Keep accent nodes next to
   * each other. Different numbers make neighbours move as separate pieces, e.g. `1` and `2` for two bags.
   */
  accent?: boolean | number;
  /** This shape takes the `fill` option. */
  fillable?: boolean;
  /** This shape is always filled with the icon colour, in every variant. */
  filled?: boolean;
  /**
   * Role in the `duotone` and `filled` variants. Unset nodes stay plain strokes.
   * - `solid`: a closed body. Tinted in duotone, filled in filled.
   * - `cut`: a detail inside a body. Drawn as a gap (stroke-wide cut-out) in filled.
   * - `hole`: like `cut`, but the whole shape is cut out.
   * - `inset`: a body that also cuts its own outline, so it reads apart from bodies it overlaps.
   */
  shape?: "solid" | "cut" | "hole" | "inset";
}

export interface IconDefinition {
  /** kebab-case name, e.g. `arrow-right`. */
  name: string;
  /** Group used by docs and pickers, e.g. `navigation`, `media`. */
  category?: string;
  /** The micro-motion this icon plays on hover / focus / active. */
  accent: AccentName;
  /** Point the accent turns or scales around, `[x, y]` on the 24 × 24 grid. Default: set by the accent, from the moving strokes. */
  pivot?: [number, number];
  /** Multiplies the accent's travel, angle or scale. Raise it for small parts. Default 1. Full turns ignore it. */
  amplitude?: number;
  nodes: IconNode[];
}
