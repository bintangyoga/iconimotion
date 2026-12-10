import { createIcon } from "../core/createIcon";

export const HurricaneIcon = /* @__PURE__ */ createIcon({
  name: "hurricane",
  category: "weather",
  accent: "spin",
  nodes: [
    { d: "M12 8.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
    { d: "M8.5 12c0-5 4-8 10-8", accent: true },
    { d: "M15.5 12C15.5 17 11.5 20 5.5 20", accent: true },
  ],
});
