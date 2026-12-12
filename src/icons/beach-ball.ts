import { createIcon } from "../core/createIcon";

export const BeachBallIcon = /* @__PURE__ */ createIcon({
  name: "beach-ball",
  category: "baby",
  accent: "spin",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 10.25a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "cut" },
    { d: "M12 10.25C10 8.5 9.75 6 11.75 3.5", accent: true, shape: "cut" },
    { d: "M13.52 12.88C16.03 12.02 18.32 13.05 19.49 16.03", accent: true, shape: "cut" },
    { d: "M10.48 12.88C9.97 15.48 7.93 16.95 4.76 16.47", accent: true, shape: "cut" },
  ],
});
