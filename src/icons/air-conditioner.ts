import { createIcon } from "../core/createIcon";

export const AirConditionerIcon = /* @__PURE__ */ createIcon({
  name: "air-conditioner",
  category: "household",
  accent: "nudge-down",
  nodes: [
    { d: "M5 4H19a2.5 2.5 0 0 1 2.5 2.5V10.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V6.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M5.5 10L18.5 10", shape: "cut" },
    { d: "M7 15.5L6 19", accent: true },
    { d: "M12 15.5L12 19.5", accent: true },
    { d: "M17 15.5L18 19", accent: true },
  ],
});
