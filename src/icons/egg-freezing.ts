import { createIcon } from "../core/createIcon";

export const EggFreezingIcon = /* @__PURE__ */ createIcon({
  name: "egg-freezing",
  category: "pregnancy",
  accent: "flake",
  pivot: [17.5, 17.5],
  nodes: [
    { d: "M12.67 16.2A6.75 6.75 0 1 1 16.2 12.67" },
    { d: "M11.5 6.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
    { d: "M17.5 14L17.5 21", accent: true },
    { d: "M20.53 15.75L14.47 19.25", accent: true },
    { d: "M20.53 19.25L14.47 15.75", accent: true },
  ],
});
