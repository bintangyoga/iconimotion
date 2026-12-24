import { createIcon } from "../core/createIcon";

export const SpinWheelIcon = /* @__PURE__ */ createIcon({
  name: "spin-wheel",
  category: "marketplace",
  accent: "spin",
  pivot: [12, 13.5],
  nodes: [
    { d: "M12 2.5L13.5 2.5Q14 2.5 13.74 2.93L12.26 5.32Q12 5.75 11.74 5.32L10.26 2.93Q10 2.5 10.5 2.5Z", filled: true, shape: "solid" },
    { d: "M12 5.75a7.75 7.75 0 1 1 0 15.5a7.75 7.75 0 1 1 0 -15.5", accent: true, shape: "solid" },
    { d: "M12 13.5L19.75 13.5", accent: true, shape: "cut" },
    { d: "M12 13.5L15.88 20.21", accent: true, shape: "cut" },
    { d: "M12 13.5L8.13 20.21", accent: true, shape: "cut" },
    { d: "M12 13.5L4.25 13.5", accent: true, shape: "cut" },
    { d: "M12 13.5L8.12 6.79", accent: true, shape: "cut" },
    { d: "M12 13.5L15.88 6.79", accent: true, shape: "cut" },
  ],
});
