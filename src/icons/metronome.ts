import { createIcon } from "../core/createIcon";

export const MetronomeIcon = /* @__PURE__ */ createIcon({
  name: "metronome",
  category: "music",
  accent: "needle",
  nodes: [
    { d: "M12 3.5L14 3.5Q15.5 3.5 15.84 4.96L19.16 19.04Q19.5 20.5 18 20.5L6 20.5Q4.5 20.5 4.84 19.04L8.16 4.96Q8.5 3.5 10 3.5Z", shape: "solid" },
    { d: "M6.2 16L17.8 16", shape: "cut" },
    { d: "M12 16L15.2 7", accent: true, shape: "cut" },
    { d: "M14.5 7.9a1.1 1.1 0 1 1 0 2.2a1.1 1.1 0 1 1 0 -2.2", accent: true, shape: "cut" },
  ],
});
