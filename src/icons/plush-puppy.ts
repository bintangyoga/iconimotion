import { createIcon } from "../core/createIcon";

export const PlushPuppyIcon = /* @__PURE__ */ createIcon({
  name: "plush-puppy",
  category: "baby",
  accent: "wiggle",
  nodes: [
    { d: "M12 6.5a6 6 0 1 1 0 12a6 6 0 1 1 0 -12", shape: "solid" },
    { d: "M8 8C5 6.75 3 9 3.25 13c.1 1.75 1.25 2.75 2.5 2.25", accent: true },
    { d: "M16 8c3-1.25 5 1 4.75 5-.1 1.75-1.25 2.75-2.5 2.25", accent: true },
    { d: "M10 11.5h.01", shape: "cut" },
    { d: "M14 11.5h.01", shape: "cut" },
    { d: "M12 13.5a1.5 1 0 1 1 0 2a1.5 1 0 1 1 0 -2", shape: "cut" },
  ],
});
