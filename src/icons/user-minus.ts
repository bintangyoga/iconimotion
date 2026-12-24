import { createIcon } from "../core/createIcon";

export const UserMinusIcon = /* @__PURE__ */ createIcon({
  name: "user-minus",
  category: "people",
  accent: "pulse",
  amplitude: 2.2,
  nodes: [
    { d: "M3.5 20a6.5 6.5 0 0 1 13 0" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M16 11L21.5 11", accent: true },
  ],
});
