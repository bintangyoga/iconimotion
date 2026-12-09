import { createIcon } from "../core/createIcon";

export const SpiritLevelIcon = /* @__PURE__ */ createIcon({
  name: "spirit-level",
  category: "construction",
  accent: "nudge-right",
  nodes: [
    { d: "M4 8.5H20a2 2 0 0 1 2 2V13.5a2 2 0 0 1 -2 2H4a2 2 0 0 1 -2 -2V10.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M10.25 10.25H13.75a1.75 1.75 0 0 1 1.75 1.75V12a1.75 1.75 0 0 1 -1.75 1.75H10.25a1.75 1.75 0 0 1 -1.75 -1.75V12a1.75 1.75 0 0 1 1.75 -1.75Z", shape: "cut" },
    { d: "M5 10.5L5 13.5", shape: "cut" },
    { d: "M19 10.5L19 13.5", shape: "cut" },
    { d: "M11 12h.01", accent: true, shape: "cut" },
  ],
});
