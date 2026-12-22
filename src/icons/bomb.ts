import { createIcon } from "../core/createIcon";

export const BombIcon = /* @__PURE__ */ createIcon({
  name: "bomb",
  category: "general",
  accent: "pulse",
  amplitude: 2.5,
  nodes: [
    { d: "M10 8a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M14.6 9.9L16 8.5" },
    { d: "M16 8.5c.4-1.4 1.2-2 2.3-2.1" },
    { d: "M20 2.3C20.14 3.32 20.68 3.86 21.7 4C20.68 4.14 20.14 4.68 20 5.7C19.86 4.68 19.32 4.14 18.3 4C19.32 3.86 19.86 3.32 20 2.3Z", accent: true, shape: "solid" },
  ],
});
