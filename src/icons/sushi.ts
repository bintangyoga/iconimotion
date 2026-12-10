import { createIcon } from "../core/createIcon";

export const SushiIcon = /* @__PURE__ */ createIcon({
  name: "sushi",
  category: "food",
  accent: "pop",
  nodes: [
    { d: "M4.5 8.5v7c0 2.2 3.4 4 7.5 4s7.5-1.8 7.5-4v-7", shape: "solid" },
    { d: "M12 4.5a7.5 4 0 1 1 0 8a7.5 4 0 1 1 0 -8", shape: "solid" },
    { d: "M4.5 8.5a7.5 4 0 0 0 15 0", shape: "cut" },
    { d: "M12 6.75a3.75 1.75 0 1 1 0 3.5a3.75 1.75 0 1 1 0 -3.5", accent: true, shape: "cut" },
  ],
});
