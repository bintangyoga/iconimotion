import { createIcon } from "../core/createIcon";

export const AngryIcon = /* @__PURE__ */ createIcon({
  name: "angry",
  category: "general",
  accent: "wiggle",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M8.5 16.5a4.5 4.5 0 0 1 7 0", shape: "cut" },
    { d: "M7.5 7.75L10 9.25", shape: "cut" },
    { d: "M16.5 7.75L14 9.25", shape: "cut" },
    { d: "M9 11.5h.01", shape: "cut" },
    { d: "M15 11.5h.01", shape: "cut" },
  ],
});
