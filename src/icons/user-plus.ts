import { createIcon } from "../core/createIcon";

export const UserPlusIcon = /* @__PURE__ */ createIcon({
  name: "user-plus",
  category: "people",
  accent: "turn",
  nodes: [
    { d: "M3.5 20a6.5 6.5 0 0 1 13 0" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M19 8L19 14", accent: true },
    { d: "M16 11L22 11", accent: true },
  ],
});
