import { createIcon } from "../core/createIcon";

export const UserCheckIcon = /* @__PURE__ */ createIcon({
  name: "user-check",
  category: "people",
  accent: "redraw",
  nodes: [
    { d: "M3.5 20a6.5 6.5 0 0 1 13 0" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M16 11L17.58 12.58Q18 13 18.42 12.58L21.5 9.5", accent: true },
  ],
});
