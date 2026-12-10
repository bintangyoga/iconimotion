import { createIcon } from "../core/createIcon";

export const SnowmanIcon = /* @__PURE__ */ createIcon({
  name: "snowman",
  category: "weather",
  accent: "wiggle",
  nodes: [
    { d: "M12 3.5a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", shape: "solid" },
    { d: "M12 10.25a5.25 5.25 0 1 1 0 10.5a5.25 5.25 0 1 1 0 -10.5", shape: "solid" },
    { d: "M12 13.75h.01", shape: "cut" },
    { d: "M12 17.25h.01", shape: "cut" },
    { d: "M6.75 13.5L3.5 11.5", accent: true },
    { d: "M17.25 13.5L20.5 11.5", accent: true },
  ],
});
