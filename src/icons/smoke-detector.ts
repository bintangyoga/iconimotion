import { createIcon } from "../core/createIcon";

export const SmokeDetectorIcon = /* @__PURE__ */ createIcon({
  name: "smoke-detector",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M3 4L21 4" },
    { d: "M5.5 4h13v1.5a4 4 0 0 1-4 4h-5a4 4 0 0 1-4-4Z", shape: "solid" },
    { d: "M12 6.25h.01", shape: "cut" },
    { d: "M9 20.5c-1.5-1.25-1.5-2.75 0-4s1.5-2.75 0-4", accent: true },
    { d: "M15 20.5c-1.5-1.25-1.5-2.75 0-4s1.5-2.75 0-4", accent: true },
  ],
});
