import { createIcon } from "../core/createIcon";

export const MouseIcon = /* @__PURE__ */ createIcon({
  name: "mouse",
  category: "devices",
  accent: "nudge-down",
  nodes: [
    { d: "M12 3H12a6 6 0 0 1 6 6V15a6 6 0 0 1 -6 6H12a6 6 0 0 1 -6 -6V9a6 6 0 0 1 6 -6Z", shape: "solid" },
    { d: "M12 6.5L12 9.5", accent: true, shape: "cut" },
  ],
});
