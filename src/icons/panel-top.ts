import { createIcon } from "../core/createIcon";

export const PanelTopIcon = /* @__PURE__ */ createIcon({
  name: "panel-top",
  category: "dashboard",
  accent: "nudge-down",
  nodes: [
    { d: "M6.5 4.5H17.5a3 3 0 0 1 3 3V16.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V7.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", accent: true, shape: "cut" },
  ],
});
