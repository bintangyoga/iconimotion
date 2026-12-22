import { createIcon } from "../core/createIcon";

export const EqualizerIcon = /* @__PURE__ */ createIcon({
  name: "equalizer",
  category: "music",
  accent: "beat",
  pivot: [12, 20],
  nodes: [
    { d: "M4.5 20L4.5 14", accent: true },
    { d: "M8.25 20L8.25 8", accent: true },
    { d: "M12 20L12 4.5", accent: true },
    { d: "M15.75 20L15.75 11", accent: true },
    { d: "M19.5 20L19.5 16", accent: true },
  ],
});
