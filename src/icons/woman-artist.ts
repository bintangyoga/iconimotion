import { createIcon } from "../core/createIcon";

export const WomanArtistIcon = /* @__PURE__ */ createIcon({
  name: "woman-artist",
  category: "women",
  accent: "wiggle",
  nodes: [
    { d: "M3 20.5A5.5 5.5 0 0 1 14 20.5" },
    { d: "M8.5 7a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M8.5 4.5a1.8 1.25 0 1 1 0 2.5a1.8 1.25 0 1 1 0 -2.5", filled: true, shape: "solid" },
    { d: "M17 3.5a4.5 4.5 0 1 0 0 9c.8 0 1.2-.6.9-1.3-.4-.8.1-1.7 1-1.7h.9c1.2 0 1.7-.9 1.7-2C21.5 5.4 19.5 3.5 17 3.5Z", accent: true, shape: "solid" },
    { d: "M15 6.25h.01", shape: "cut" },
    { d: "M17.5 5.5h.01", shape: "cut" },
    { d: "M15 9h.01", shape: "cut" },
  ],
});
