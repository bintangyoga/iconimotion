import { createIcon } from "../core/createIcon";

export const EclipseIcon = /* @__PURE__ */ createIcon({
  name: "eclipse",
  category: "weather",
  accent: "nudge-right",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 3.5a6.25 6.25 0 1 0 8.5 8.5", accent: true, shape: "cut" },
  ],
});
