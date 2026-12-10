import { createIcon } from "../core/createIcon";

export const ScanBarcodeIcon = /* @__PURE__ */ createIcon({
  name: "scan-barcode",
  category: "commerce",
  accent: "redraw",
  nodes: [
    { d: "M4 8.5L4 6Q4 4 6 4L8.5 4" },
    { d: "M15.5 4L18 4Q20 4 20 6L20 8.5" },
    { d: "M20 15.5L20 18Q20 20 18 20L15.5 20" },
    { d: "M8.5 20L6 20Q4 20 4 18L4 15.5" },
    { d: "M8 8.5L8 15.5", accent: true },
    { d: "M11 8.5L11 15.5", accent: true },
    { d: "M13.5 8.5L13.5 15.5", accent: true },
    { d: "M16 8.5L16 15.5", accent: true },
  ],
});
