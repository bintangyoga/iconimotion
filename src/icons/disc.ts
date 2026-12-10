import { createIcon } from "../core/createIcon";

export const DiscIcon = /* @__PURE__ */ createIcon({
  name: "disc",
  category: "music",
  accent: "spin",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 9.25a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "hole" },
    { d: "M6.2 10.45A6 6 0 0 1 10.45 6.2", accent: true, shape: "cut" },
  ],
});
