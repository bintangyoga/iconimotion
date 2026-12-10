import { createIcon } from "../core/createIcon";

export const StudentCardIcon = /* @__PURE__ */ createIcon({
  name: "student-card",
  category: "education",
  accent: "redraw",
  nodes: [
    { d: "M5 5H19a2.5 2.5 0 0 1 2.5 2.5V16.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V7.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M9.75 9.12L11.05 9.78Q11.5 10 11.05 10.22L8.45 11.53Q8 11.75 7.55 11.53L4.95 10.22Q4.5 10 4.95 9.78L7.55 8.47Q8 8.25 8.45 8.47Z", shape: "cut" },
    { d: "M6 11v2.25c.6.5 1.3.75 2 .75s1.4-.25 2-.75V11", shape: "cut" },
    { d: "M14 10L18.5 10", accent: true, shape: "cut" },
    { d: "M14 13.5L17 13.5", accent: true, shape: "cut" },
  ],
});
