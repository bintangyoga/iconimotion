import { createIcon } from "../core/createIcon";

export const BaggageClaimIcon = /* @__PURE__ */ createIcon({
  name: "baggage-claim",
  category: "travel",
  accent: "nudge-right",
  nodes: [
    { d: "M9 8H15a2 2 0 0 1 2 2V13.5a2 2 0 0 1 -2 2H9a2 2 0 0 1 -2 -2V10a2 2 0 0 1 2 -2Z", accent: true, shape: "solid" },
    { d: "M10 8V6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v2", accent: true },
    { d: "M3.5 18.5L20.5 18.5" },
    { d: "M6 21h.01" },
    { d: "M12 21h.01" },
    { d: "M18 21h.01" },
  ],
});
