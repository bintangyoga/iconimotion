import { createIcon } from "../core/createIcon";

export const LightSwitchIcon = /* @__PURE__ */ createIcon({
  name: "light-switch",
  category: "household",
  accent: "press",
  nodes: [
    { d: "M8.5 3H15.5a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H8.5a3 3 0 0 1 -3 -3V6a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M10.5 7H13.5a1.5 1.5 0 0 1 1.5 1.5V15.5a1.5 1.5 0 0 1 -1.5 1.5H10.5a1.5 1.5 0 0 1 -1.5 -1.5V8.5a1.5 1.5 0 0 1 1.5 -1.5Z", accent: true, shape: "cut" },
    { d: "M10.75 9.75L13.25 9.75", accent: true, shape: "cut" },
  ],
});
