import { createIcon } from "../core/createIcon";

export const WindowIcon = /* @__PURE__ */ createIcon({
  name: "window",
  category: "household",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M6.5 3.5H17.5a2 2 0 0 1 2 2V16.5a2 2 0 0 1 -2 2H6.5a2 2 0 0 1 -2 -2V5.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3 20.5L21 20.5" },
    { d: "M12 3.5L12 18.5", shape: "cut" },
    { d: "M4.5 11L19.5 11", shape: "cut" },
    { d: "M7 8.5L9 6.5", accent: true, shape: "cut" },
  ],
});
