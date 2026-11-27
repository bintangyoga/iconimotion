import { createIcon } from "../core/createIcon";

export const GlobeIcon = /* @__PURE__ */ createIcon({
  name: "globe",
  category: "travel",
  accent: "tilt",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M3 12L21 12", shape: "cut" },
    { d: "M12 3c2.4 2.4 3.6 5.4 3.6 9s-1.2 6.6-3.6 9c-2.4-2.4-3.6-5.4-3.6-9S9.6 5.4 12 3Z", shape: "cut" },
  ],
});
