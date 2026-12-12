import { createIcon } from "../core/createIcon";

export const PlacentaIcon = /* @__PURE__ */ createIcon({
  name: "placenta",
  category: "pregnancy",
  accent: "wiggle",
  nodes: [
    { d: "M12.5 2.75a6.75 6.75 0 1 1 0 13.5a6.75 6.75 0 1 1 0 -13.5", shape: "solid" },
    { d: "M12.5 9.5c-1-1.5-2.5-2-4-1.75M10 8c-.25-1-.25-1.75.25-2.75", shape: "cut" },
    { d: "M12.5 9.5c1.5-.5 2.5-1.75 2.75-3.25", shape: "cut" },
    { d: "M12.5 9.5c.5 1.5 1.75 2.25 3.25 2.25", shape: "cut" },
    { d: "M12.5 16.25c0 2.75-2.5 2.25-4 3.5S6.5 21.5 3.5 21", accent: true },
  ],
});
