import { createIcon } from "../core/createIcon";

export const DonutIcon = /* @__PURE__ */ createIcon({
  name: "donut",
  category: "food",
  accent: "spin",
  pivot: [12, 12],
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 9a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "hole" },
    { d: "M8.2 8.6L9.2 7.8", shape: "cut" },
    { d: "M15 7.3L16 8.1", shape: "cut" },
    { d: "M16.8 12.5L17.4 13.6", shape: "cut" },
    { d: "M7 13.2L7.6 14.4", shape: "cut" },
    { d: "M11.5 17.5L12.8 17.6", shape: "cut" },
  ],
});
