import { createIcon } from "../core/createIcon";

export const HandheldConsoleIcon = /* @__PURE__ */ createIcon({
  name: "handheld-console",
  category: "devices",
  accent: "press",
  amplitude: 4,
  nodes: [
    { d: "M8 2.5H16a2.5 2.5 0 0 1 2.5 2.5V19a2.5 2.5 0 0 1 -2.5 2.5H8a2.5 2.5 0 0 1 -2.5 -2.5V5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M9.7 5.5H14.3a1.2 1.2 0 0 1 1.2 1.2V9.8a1.2 1.2 0 0 1 -1.2 1.2H9.7a1.2 1.2 0 0 1 -1.2 -1.2V6.7a1.2 1.2 0 0 1 1.2 -1.2Z", shape: "cut" },
    { d: "M9.25 14L9.25 18", shape: "cut" },
    { d: "M7.25 16L11.25 16", shape: "cut" },
    { d: "M15.5 14.5h.01", accent: true, shape: "cut" },
    { d: "M13.75 17.25h.01", accent: true, shape: "cut" },
  ],
});
