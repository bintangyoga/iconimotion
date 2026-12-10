import { createIcon } from "../core/createIcon";

export const ScanCodeIcon = /* @__PURE__ */ createIcon({
  name: "scan-code",
  category: "developer",
  accent: "pulse",
  nodes: [
    { d: "M3.5 8L3.5 5.5Q3.5 3.5 5.5 3.5L8 3.5" },
    { d: "M16 3.5L18.5 3.5Q20.5 3.5 20.5 5.5L20.5 8" },
    { d: "M3.5 16L3.5 18.5Q3.5 20.5 5.5 20.5L8 20.5" },
    { d: "M16 20.5L18.5 20.5Q20.5 20.5 20.5 18.5L20.5 16" },
    { d: "M10 9L8.46 10.85Q7.5 12 8.46 13.15L10 15", accent: true },
    { d: "M14 9L15.54 10.85Q16.5 12 15.54 13.15L14 15", accent: true },
  ],
});
