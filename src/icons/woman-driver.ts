import { createIcon } from "../core/createIcon";

export const WomanDriverIcon = /* @__PURE__ */ createIcon({
  name: "woman-driver",
  category: "women",
  accent: "wiggle",
  amplitude: 2.5,
  nodes: [
    { d: "M3 20.5A5.5 5.5 0 0 1 14 20.5" },
    { d: "M8.5 7a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M8.5 4.5a1.8 1.25 0 1 1 0 2.5a1.8 1.25 0 1 1 0 -2.5", filled: true, shape: "solid" },
    { d: "M17.5 4.25a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "solid" },
    { d: "M17.5 7a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", accent: true, shape: "cut" },
    { d: "M13.75 8L16.5 8", accent: true, shape: "cut" },
    { d: "M18.5 8L21.25 8", accent: true, shape: "cut" },
    { d: "M17.5 9L17.5 11.75", accent: true, shape: "cut" },
  ],
});
