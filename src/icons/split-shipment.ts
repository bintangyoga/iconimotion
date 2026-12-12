import { createIcon } from "../core/createIcon";

export const SplitShipmentIcon = /* @__PURE__ */ createIcon({
  name: "split-shipment",
  category: "marketplace",
  accent: "nudge-right",
  nodes: [
    { d: "M4 8.5H8a1.5 1.5 0 0 1 1.5 1.5V14a1.5 1.5 0 0 1 -1.5 1.5H4a1.5 1.5 0 0 1 -1.5 -1.5V10a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M2.5 10.75L9.5 10.75", shape: "cut" },
    { d: "M6 8.5L6 10.75", shape: "cut" },
    { d: "M11 12h1.5c2.5 0 3-5.5 5.5-5.5h1.5", accent: true },
    { d: "M12.5 12c2.5 0 3 5.5 5.5 5.5h1.5", accent: true },
    { d: "M18 4.5L19 5.5Q20 6.5 19 7.5L18 8.5", accent: true },
    { d: "M18 15.5L19 16.5Q20 17.5 19 18.5L18 19.5", accent: true },
  ],
});
