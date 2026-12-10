import { createIcon } from "../core/createIcon";

export const PauseCircleIcon = /* @__PURE__ */ createIcon({
  name: "pause-circle",
  category: "media",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M10 9L10 15", accent: true, shape: "cut" },
    { d: "M14 9L14 15", accent: true, shape: "cut" },
  ],
});
