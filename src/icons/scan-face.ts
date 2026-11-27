import { createIcon } from "../core/createIcon";

export const ScanFaceIcon = /* @__PURE__ */ createIcon({
  name: "scan-face",
  category: "security",
  accent: "blink",
  nodes: [
    { d: "M4 8.5L4 6Q4 4 6 4L8.5 4" },
    { d: "M15.5 4L18 4Q20 4 20 6L20 8.5" },
    { d: "M20 15.5L20 18Q20 20 18 20L15.5 20" },
    { d: "M8.5 20L6 20Q4 20 4 18L4 15.5" },
    { d: "M9.5 10h.01", accent: true },
    { d: "M14.5 10h.01", accent: true },
    { d: "M9 14.5a4 4 0 0 0 6 0" },
  ],
});
