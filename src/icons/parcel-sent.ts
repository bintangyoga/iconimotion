import { createIcon } from "../core/createIcon";

export const ParcelSentIcon = /* @__PURE__ */ createIcon({
  name: "parcel-sent",
  category: "marketplace",
  accent: "nudge-right",
  nodes: [
    { d: "M11.5 5.5H19a2 2 0 0 1 2 2V16.5a2 2 0 0 1 -2 2H11.5a2 2 0 0 1 -2 -2V7.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M9.5 9L21 9", shape: "cut" },
    { d: "M15.25 5.5L15.25 9", shape: "cut" },
    { d: "M2.5 9L7 9", accent: true },
    { d: "M4 12L7 12", accent: true },
    { d: "M5 15L7 15", accent: true },
  ],
});
