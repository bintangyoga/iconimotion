import { createIcon } from "../core/createIcon";

export const RabbitIcon = /* @__PURE__ */ createIcon({
  name: "rabbit",
  category: "nature",
  accent: "wiggle",
  nodes: [
    { d: "M12 9.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", shape: "solid" },
    { d: "M10 14.25h.01", shape: "cut" },
    { d: "M14 14.25h.01", shape: "cut" },
    { d: "M11 17L11.68 17.51Q12 17.75 12.32 17.51L13 17", shape: "cut" },
    { d: "M8.95 2.56A1.9 3.75 -10 1 1 10.25 9.94A1.9 3.75 -10 1 1 8.95 2.56", accent: true, shape: "solid" },
    { d: "M15.05 2.56A1.9 3.75 10 1 1 13.75 9.94A1.9 3.75 10 1 1 15.05 2.56", accent: true, shape: "solid" },
  ],
});
