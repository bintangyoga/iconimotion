import { createIcon } from "../core/createIcon";

export const VinylIcon = /* @__PURE__ */ createIcon({
  name: "vinyl",
  category: "music",
  accent: "spin",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M6.63 8.9A6.2 6.2 0 0 1 15.1 6.63", accent: true, shape: "cut" },
    { d: "M17.37 15.1A6.2 6.2 0 0 1 8.9 17.37", accent: true, shape: "cut" },
    { d: "M12 9.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "hole" },
  ],
});
