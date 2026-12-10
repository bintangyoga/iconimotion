import { createIcon } from "../core/createIcon";

export const ScreenShareIcon = /* @__PURE__ */ createIcon({
  name: "screen-share",
  category: "media",
  accent: "nudge-up",
  nodes: [
    { d: "M6 4H18a3 3 0 0 1 3 3V13.5a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 16.5L12 20" },
    { d: "M8 20L16 20" },
    { d: "M12 13L12 7.5", accent: true, shape: "cut" },
    { d: "M9.5 10L10.94 8.56Q12 7.5 13.06 8.56L14.5 10", accent: true, shape: "cut" },
  ],
});
