import { createIcon } from "../core/createIcon";

export const BoardingPassIcon = /* @__PURE__ */ createIcon({
  name: "boarding-pass",
  category: "travel",
  accent: "tilt",
  nodes: [
    { d: "M3.5 8.5V7.5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v1a3.5 3.5 0 0 0 0 7v1a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2v-1a3.5 3.5 0 0 0 0-7Z", shape: "solid" },
    { d: "M15 9L15 15", shape: "cut" },
    { d: "M6.5 12L12 12", accent: true, shape: "cut" },
    { d: "M8.25 9L9.48 11.46Q9.75 12 9.48 12.54L8.25 15", accent: true, shape: "cut" },
  ],
});
