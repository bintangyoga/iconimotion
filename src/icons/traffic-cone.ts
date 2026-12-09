import { createIcon } from "../core/createIcon";

export const TrafficConeIcon = /* @__PURE__ */ createIcon({
  name: "traffic-cone",
  category: "construction",
  accent: "wiggle",
  nodes: [
    { d: "M12 3.5L13.3 3.5Q14.5 3.5 14.78 4.67L17.72 16.83Q18 18 16.8 18L7.2 18Q6 18 6.28 16.83L9.22 4.67Q9.5 3.5 10.7 3.5Z", shape: "solid" },
    { d: "M4.75 18H19.25a1.25 1.25 0 0 1 1.25 1.25V19.25a1.25 1.25 0 0 1 -1.25 1.25H4.75a1.25 1.25 0 0 1 -1.25 -1.25V19.25a1.25 1.25 0 0 1 1.25 -1.25Z", shape: "solid" },
    { d: "M8.9 9L15.1 9", accent: true, shape: "cut" },
    { d: "M7.8 13.5L16.2 13.5", accent: true, shape: "cut" },
  ],
});
