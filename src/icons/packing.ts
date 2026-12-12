import { createIcon } from "../core/createIcon";

export const PackingIcon = /* @__PURE__ */ createIcon({
  name: "packing",
  category: "marketplace",
  accent: "nudge-down",
  nodes: [
    { d: "M4.5 11v7a2.5 2.5 0 0 0 2.5 2.5h10a2.5 2.5 0 0 0 2.5-2.5v-7Z", shape: "solid" },
    { d: "M4.5 11L2.9 8.19Q2.5 7.5 3.3 7.5L7.5 7.5" },
    { d: "M19.5 11L21.1 8.19Q21.5 7.5 20.7 7.5L16.5 7.5" },
    { d: "M12 2.5L12 9", accent: true },
    { d: "M9.5 6.5L10.94 7.94Q12 9 13.06 7.94L14.5 6.5", accent: true },
  ],
});
