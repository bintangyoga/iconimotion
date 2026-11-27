import { createIcon } from "../core/createIcon";

export const WifiIcon = /* @__PURE__ */ createIcon({
  name: "wifi",
  category: "devices",
  accent: "redraw",
  nodes: [
    { d: "M12 18.5h.01" },
    { d: "M9.17 15.67A4 4 0 0 1 14.83 15.67", accent: true },
    { d: "M6.34 12.84A8 8 0 0 1 17.66 12.84", accent: true },
    { d: "M3.51 10.01A12 12 0 0 1 20.49 10.01", accent: true },
  ],
});
