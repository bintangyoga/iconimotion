import { createIcon } from "../core/createIcon";

export const ParcelLockerIcon = /* @__PURE__ */ createIcon({
  name: "parcel-locker",
  category: "marketplace",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M6 3H18a2.5 2.5 0 0 1 2.5 2.5V18.5a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V5.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M12 3L12 21", shape: "cut" },
    { d: "M3.5 9L20.5 9", shape: "cut" },
    { d: "M3.5 15L20.5 15", shape: "cut" },
    { d: "M9.75 6h.01", shape: "cut" },
    { d: "M14.25 6h.01", shape: "cut" },
    { d: "M9.75 18h.01", shape: "cut" },
    { d: "M14.25 18h.01", shape: "cut" },
    { d: "M9.75 12h.01", accent: true, shape: "cut" },
    { d: "M14.25 12h.01", accent: true, shape: "cut" },
  ],
});
