import { createIcon } from "../core/createIcon";

export const UserXIcon = /* @__PURE__ */ createIcon({
  name: "user-x",
  category: "people",
  accent: "turn",
  nodes: [
    { d: "M3.5 20a6.5 6.5 0 0 1 13 0" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M16.75 8.75L21 13", accent: true },
    { d: "M21 8.75L16.75 13", accent: true },
  ],
});
