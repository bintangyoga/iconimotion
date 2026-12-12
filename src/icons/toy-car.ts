import { createIcon } from "../core/createIcon";

export const ToyCarIcon = /* @__PURE__ */ createIcon({
  name: "toy-car",
  category: "baby",
  accent: "nudge-right",
  nodes: [
    { d: "M4 16.5v-3a2 2 0 0 1 2-2h1.25l2.5-3.5h4.5l2.5 3.5H18a2 2 0 0 1 2 2v3Z", shape: "solid" },
    { d: "M8 15.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M16 15.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M12 8L12 5.75", accent: true },
    { d: "M10.25 2.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
    { d: "M13.75 2.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "solid" },
  ],
});
