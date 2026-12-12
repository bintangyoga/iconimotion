import { createIcon } from "../core/createIcon";

export const FootballBootIcon = /* @__PURE__ */ createIcon({
  name: "football-boot",
  category: "clothing",
  accent: "nudge-right",
  nodes: [
    { d: "M4 8.5h4.5l2 2.5 6.5 2.25a4 4 0 0 1 3 3.75v.5H4Z", shape: "solid" },
    { d: "M4 17.5L20.5 17.5", shape: "cut" },
    { d: "M6 17.5L6 20", accent: true },
    { d: "M9 17.5L9 20", accent: true },
    { d: "M14 17.5L14 20", accent: true },
    { d: "M18 17.5L18 20", accent: true },
    { d: "M8 14.75L10 12.5", shape: "cut" },
    { d: "M11 15L13 12.75", shape: "cut" },
  ],
});
