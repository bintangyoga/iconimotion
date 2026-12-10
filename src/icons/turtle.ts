import { createIcon } from "../core/createIcon";

export const TurtleIcon = /* @__PURE__ */ createIcon({
  name: "turtle",
  category: "nature",
  accent: "nudge-right",
  nodes: [
    { d: "M3 15a7 7.5 0 0 1 14 0Z", shape: "solid" },
    { d: "M11.8 12.79L11.5 13.31Q11.2 13.83 10.6 13.83L9.4 13.83Q8.8 13.83 8.5 13.31L7.9 12.27Q7.6 11.75 7.9 11.23L8.5 10.19Q8.8 9.67 9.4 9.67L10.6 9.67Q11.2 9.67 11.5 10.19L12.1 11.23Q12.4 11.75 12.1 12.27Z", shape: "cut" },
    { d: "M6 15L5.5 18" },
    { d: "M14 15L14.5 18" },
    { d: "M3 15L2.5 16.5" },
    { d: "M19.25 10.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
    { d: "M17 15L17.6 14.6", accent: true },
  ],
});
