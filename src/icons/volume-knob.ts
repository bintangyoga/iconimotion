import { createIcon } from "../core/createIcon";

export const VolumeKnobIcon = /* @__PURE__ */ createIcon({
  name: "volume-knob",
  category: "music",
  accent: "needle",
  pivot: [12, 13],
  nodes: [
    { d: "M12 7a6 6 0 1 1 0 12a6 6 0 1 1 0 -12", shape: "solid" },
    { d: "M12 13L8.8 9.8", accent: true, shape: "cut" },
    { d: "M6.17 18.83L5.28 19.72" },
    { d: "M4.38 9.84L3.22 9.36" },
    { d: "M12 4.75L12 3.5" },
    { d: "M19.62 9.84L20.78 9.36" },
    { d: "M17.83 18.83L18.72 19.72" },
  ],
});
