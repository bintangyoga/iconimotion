import { createIcon } from "../core/createIcon";

export const SinkIcon = /* @__PURE__ */ createIcon({
  name: "sink",
  category: "household",
  accent: "nudge-down",
  nodes: [
    { d: "M9 11V6.5a3 3 0 0 1 6 0v1" },
    { d: "M3.5 11h17v1a6 6 0 0 1-6 6h-5a6 6 0 0 1-6-6Z", shape: "solid" },
    { d: "M12 18L12 20.5" },
    { d: "M9 20.5L15 20.5" },
    { d: "M15 9.5h.01", accent: true },
  ],
});
