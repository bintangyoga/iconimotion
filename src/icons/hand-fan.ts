import { createIcon } from "../core/createIcon";

export const HandFanIcon = /* @__PURE__ */ createIcon({
  name: "hand-fan",
  category: "women",
  accent: "swing",
  nodes: [
    { d: "M12 19 4.2 10.75a10.5 10.5 0 0 1 15.6 0Z", shape: "solid" },
    { d: "M12 19L9.77 12.88", shape: "cut" },
    { d: "M12 19L12 12.49", shape: "cut" },
    { d: "M12 19L14.23 12.88", shape: "cut" },
    { d: "M12 17.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
    { d: "M12 20.5L12 21.5", accent: true },
  ],
});
