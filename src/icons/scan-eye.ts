import { createIcon } from "../core/createIcon";

export const ScanEyeIcon = /* @__PURE__ */ createIcon({
  name: "scan-eye",
  category: "security",
  accent: "blink",
  nodes: [
    { d: "M4 8.5L4 6Q4 4 6 4L8.5 4" },
    { d: "M15.5 4L18 4Q20 4 20 6L20 8.5" },
    { d: "M20 15.5L20 18Q20 20 18 20L15.5 20" },
    { d: "M8.5 20L6 20Q4 20 4 18L4 15.5" },
    { d: "M7 12c1.3-2.2 3-3.25 5-3.25s3.7 1.05 5 3.25c-1.3 2.2-3 3.25-5 3.25S8.3 14.2 7 12Z", accent: true, shape: "solid" },
    { d: "M12 12h.01", accent: true, shape: "cut" },
  ],
});
