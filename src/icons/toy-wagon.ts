import { createIcon } from "../core/createIcon";

export const ToyWagonIcon = /* @__PURE__ */ createIcon({
  name: "toy-wagon",
  category: "baby",
  accent: "nudge-right",
  nodes: [
    { d: "M5.5 10H14.5a2 2 0 0 1 2 2V14a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V12a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3.5 12.75L16.5 12.75", shape: "cut" },
    { d: "M7 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M13.5 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M16.5 13L20.25 6.5", accent: true },
    { d: "M18.75 5.75L21.5 7.25", accent: true },
  ],
});
