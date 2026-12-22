import { createIcon } from "../core/createIcon";

export const FirstBirthdayIcon = /* @__PURE__ */ createIcon({
  name: "first-birthday",
  category: "baby",
  accent: "sway",
  pivot: [12, 5.5],
  amplitude: 2.5,
  nodes: [
    { d: "M7 12H17a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H7a2.5 2.5 0 0 1 -2.5 -2.5V14.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M4.5 15.5c1.25 1 2.5 1 3.75 0s2.5-1 3.75 0 2.5 1 3.75 0 2.5-1 3.75 0", shape: "cut" },
    { d: "M10.25 8.25L11.54 7.14Q12 6.75 12 7.35L12 12" },
    { d: "M12 5.25c-.7-.7-.7-1.6 0-2.5.7.9.7 1.8 0 2.5Z", accent: true, shape: "solid" },
  ],
});
