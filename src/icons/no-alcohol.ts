import { createIcon } from "../core/createIcon";

export const NoAlcoholIcon = /* @__PURE__ */ createIcon({
  name: "no-alcohol",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8.94 6.22L15.06 6.22L15.4 9.28A3.4 3.4 0 0 1 8.6 9.28Z", shape: "cut" },
    { d: "M8.87 8.94L15.13 8.94", shape: "cut" },
    { d: "M12 12.68L12 17.78", shape: "cut" },
    { d: "M9.62 17.78L14.38 17.78", shape: "cut" },
    { d: "M5.64 5.64L18.36 18.36", accent: true, shape: "cut" },
  ],
});
