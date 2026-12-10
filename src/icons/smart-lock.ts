import { createIcon } from "../core/createIcon";

export const SmartLockIcon = /* @__PURE__ */ createIcon({
  name: "smart-lock",
  category: "security",
  accent: "pulse",
  nodes: [
    { d: "M9.5 2.5H14.5a3 3 0 0 1 3 3V18.5a3 3 0 0 1 -3 3H9.5a3 3 0 0 1 -3 -3V5.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M10 6.5h.01", accent: true, shape: "cut" },
    { d: "M14 6.5h.01", accent: true, shape: "cut" },
    { d: "M10 9.75h.01", accent: true, shape: "cut" },
    { d: "M14 9.75h.01", accent: true, shape: "cut" },
    { d: "M12 13.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "cut" },
  ],
});
