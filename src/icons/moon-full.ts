import { createIcon } from "../core/createIcon";

export const MoonFullIcon = /* @__PURE__ */ createIcon({
  name: "moon-full",
  category: "weather",
  accent: "pulse",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M9.25 8a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
    { d: "M15 13.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M14.5 8.25h.01", shape: "cut" },
  ],
});
