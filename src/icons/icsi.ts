import { createIcon } from "../core/createIcon";

export const IcsiIcon = /* @__PURE__ */ createIcon({
  name: "icsi",
  category: "pregnancy",
  accent: "nudge-down-left",
  nodes: [
    { d: "M12 7a6.25 6.25 0 1 1 0 12.5a6.25 6.25 0 1 1 0 -12.5", shape: "solid" },
    { d: "M10.5 13.25a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M3.5 11.25H4.75a1 1 0 0 1 1 1V14.25a1 1 0 0 1 -1 1H3.5a1 1 0 0 1 -1 -1V12.25a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M21.5 3.25L15.25 9", accent: true },
    { d: "M15.25 9L13.25 10.85", accent: true, shape: "cut" },
  ],
});
