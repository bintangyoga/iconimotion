import { createIcon } from "../core/createIcon";

export const MoonHalfIcon = /* @__PURE__ */ createIcon({
  name: "moon-half",
  category: "weather",
  accent: "tilt",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17" },
    { d: "M12 3.5a8.5 8.5 0 0 1 0 17Z", filled: true, shape: "solid" },
  ],
});
