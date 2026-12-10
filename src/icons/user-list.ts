import { createIcon } from "../core/createIcon";

export const UserListIcon = /* @__PURE__ */ createIcon({
  name: "user-list",
  category: "people",
  accent: "redraw",
  nodes: [
    { d: "M3 20A5 5 0 0 1 13 20" },
    { d: "M8 6.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "solid" },
    { d: "M15.5 8L20.5 8", accent: true },
    { d: "M15.5 12L20.5 12", accent: true },
    { d: "M16.5 16L20.5 16", accent: true },
  ],
});
