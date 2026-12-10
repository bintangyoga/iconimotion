import { createIcon } from "../core/createIcon";

export const BloodDropIcon = /* @__PURE__ */ createIcon({
  name: "blood-drop",
  category: "health",
  accent: "nudge-down",
  nodes: [
    { d: "M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z", shape: "solid" },
    { d: "M12 11.5L12 17", accent: true, shape: "cut" },
    { d: "M9.25 14.25L14.75 14.25", accent: true, shape: "cut" },
  ],
});
