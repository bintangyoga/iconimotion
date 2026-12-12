import { createIcon } from "../core/createIcon";

export const ParcelSizeIcon = /* @__PURE__ */ createIcon({
  name: "parcel-size",
  category: "marketplace",
  accent: "pulse",
  nodes: [
    { d: "M9.5 3H19a2 2 0 0 1 2 2V13.5a2 2 0 0 1 -2 2H9.5a2 2 0 0 1 -2 -2V5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7.5 6.5L21 6.5", shape: "cut" },
    { d: "M14.25 3L14.25 6.5", shape: "cut" },
    { d: "M8.5 20L20 20", accent: true },
    { d: "M7.5 18.5L7.5 21.5", accent: true },
    { d: "M21 18.5L21 21.5", accent: true },
    { d: "M4 4L4 14.5", accent: true },
    { d: "M2.5 3L5.5 3", accent: true },
    { d: "M2.5 15.5L5.5 15.5", accent: true },
  ],
});
