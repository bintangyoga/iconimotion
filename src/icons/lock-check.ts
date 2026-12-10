import { createIcon } from "../core/createIcon";

export const LockCheckIcon = /* @__PURE__ */ createIcon({
  name: "lock-check",
  category: "security",
  accent: "redraw",
  nodes: [
    { d: "M8 10.5v-3a4 4 0 0 1 8 0v3" },
    { d: "M7.5 10.5H16.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H7.5a2.5 2.5 0 0 1 -2.5 -2.5V13a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M9.25 15.5L10.68 16.93Q11.25 17.5 11.8 16.92L14.75 13.75", accent: true, shape: "cut" },
  ],
});
