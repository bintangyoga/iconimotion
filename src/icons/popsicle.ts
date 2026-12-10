import { createIcon } from "../core/createIcon";

export const PopsicleIcon = /* @__PURE__ */ createIcon({
  name: "popsicle",
  category: "food",
  accent: "wiggle",
  nodes: [
    { d: "M7 15.5V8a5 5 0 0 1 10 0v7.5a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1Z", shape: "solid" },
    { d: "M10 7.5L10 12", shape: "cut" },
    { d: "M14 7.5L14 12", shape: "cut" },
    { d: "M12 16.5L12 21", accent: true },
  ],
});
