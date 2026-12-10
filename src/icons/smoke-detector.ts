import { createIcon } from "../core/createIcon";

export const SmokeDetectorIcon = /* @__PURE__ */ createIcon({
  name: "smoke-detector",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M3 4L21 4" },
    { d: "M5 4h14v2.5a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z", shape: "solid" },
    { d: "M12 6.5h.01", shape: "cut" },
    { d: "M6 14C7.05 13 7.95 13 9 14C10.05 15 10.95 15 12 14C13.05 13 13.95 13 15 14C16.05 15 16.95 15 18 14", accent: true },
    { d: "M7.5 18C8.55 17 9.45 17 10.5 18C11.55 19 12.45 19 13.5 18C14.55 17 15.45 17 16.5 18", accent: true },
  ],
});
