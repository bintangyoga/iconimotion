import { createIcon } from "../core/createIcon";

export const TapToPayIcon = /* @__PURE__ */ createIcon({
  name: "tap-to-pay",
  category: "commerce",
  accent: "pulse",
  nodes: [
    { d: "M13 9H18a2.5 2.5 0 0 1 2.5 2.5V18.5a2.5 2.5 0 0 1 -2.5 2.5H13a2.5 2.5 0 0 1 -2.5 -2.5V11.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M13.55 11.25H17.45a0.8 0.8 0 0 1 0.8 0.8V13.45a0.8 0.8 0 0 1 -0.8 0.8H13.55a0.8 0.8 0 0 1 -0.8 -0.8V12.05a0.8 0.8 0 0 1 0.8 -0.8Z", shape: "cut" },
    { d: "M13.25 17.5h.01", shape: "cut" },
    { d: "M15.5 17.5h.01", shape: "cut" },
    { d: "M17.75 17.5h.01", shape: "cut" },
    { d: "M7.01 9.69A3.5 3.5 0 0 1 10.19 6.51", accent: true },
    { d: "M4.02 9.43A6.5 6.5 0 0 1 9.93 3.52", accent: true },
  ],
});
