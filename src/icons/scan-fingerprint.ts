import { createIcon } from "../core/createIcon";

export const ScanFingerprintIcon = /* @__PURE__ */ createIcon({
  name: "scan-fingerprint",
  category: "security",
  accent: "redraw",
  nodes: [
    { d: "M4 8.5L4 6Q4 4 6 4L8.5 4" },
    { d: "M15.5 4L18 4Q20 4 20 6L20 8.5" },
    { d: "M20 15.5L20 18Q20 20 18 20L15.5 20" },
    { d: "M8.5 20L6 20Q4 20 4 18L4 15.5" },
    { d: "M7.5 16v-3.5a4.5 4.5 0 0 1 9 0V14", accent: true },
    { d: "M10.25 17.5v-5a1.75 1.75 0 0 1 3.5 0v4", accent: true },
  ],
});
