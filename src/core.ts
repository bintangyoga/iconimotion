// `iconimotion/core`: everything except the icons, for apps that import icons
// per category (`iconimotion/sports`) and want the provider or helpers without
// loading the full set. The root entry re-exports all of this too.
export { createIcon, defineIcon } from "./core/createIcon";
export { IconiMotionProvider, type IconiMotionProviderProps } from "./core/context";
export { iconimotionCss, injectStyles, EASINGS } from "./core/styles";
export { ACCENT_NAMES, type AccentName } from "./core/accents";
export type {
  EasingPreset,
  Entrance,
  IconComponent,
  IconDefinition,
  IconNode,
  IconOptions,
  IconProps,
  ReducedMotion,
  Time,
  Trigger,
  Variant,
} from "./types";
