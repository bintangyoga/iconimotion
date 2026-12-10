import { createIcon } from "../core/createIcon";

export const TowelRackIcon = /* @__PURE__ */ createIcon({
  name: "towel-rack",
  category: "household",
  accent: "wiggle",
  nodes: [
    { d: "M3.5 5L20.5 5" },
    { d: "M3.5 3.5L3.5 6.5" },
    { d: "M20.5 3.5L20.5 6.5" },
    { d: "M6.5 5v13.5a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2V5Z", accent: true, shape: "solid" },
    { d: "M6.5 15L17.5 15", accent: true, shape: "cut" },
  ],
});
