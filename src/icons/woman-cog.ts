import { createIcon } from "../core/createIcon";

export const WomanCogIcon = /* @__PURE__ */ createIcon({
  name: "woman-cog",
  category: "women",
  accent: "flake",
  pivot: [17.5, 17.5],
  nodes: [
    { d: "M3.5 20A6.5 6.5 0 0 1 12.54 14.02" },
    { d: "M10 6.25a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M10 3.8a1.75 1.2 0 1 1 0 2.4a1.75 1.2 0 1 1 0 -2.4", filled: true, shape: "solid" },
    { d: "M17.5 15.6a1.9 1.9 0 1 1 0 3.8a1.9 1.9 0 1 1 0 -3.8", accent: true, shape: "solid" },
    { d: "M19.4 17.5L21.2 17.5M18.45 19.15L19.35 20.7M16.55 19.15L15.65 20.7M15.6 17.5L13.8 17.5M16.55 15.85L15.65 14.3M18.45 15.85L19.35 14.3", accent: true },
  ],
});
