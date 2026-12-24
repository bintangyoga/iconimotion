import { createIcon } from "../core/createIcon";

export const UltrasoundScreenIcon = /* @__PURE__ */ createIcon({
  name: "ultrasound-screen",
  category: "pregnancy",
  accent: "wiggle",
  amplitude: 2.2,
  nodes: [
    { d: "M5 3H19a2.5 2.5 0 0 1 2.5 2.5V14.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V5.5a2.5 2.5 0 0 1 2.5 -2.5Z" },
    { d: "M9 20.5L15 20.5" },
    { d: "M12 17L12 20.5" },
    { d: "M12 5L6.31 12.29A9.25 9.25 0 0 0 17.69 12.29Z", shape: "solid" },
    { d: "M10.54 10.62A1.62 1.62 0 1 1 13.03 9.83C14 10.66 14.21 12.6 12.99 13.43C12.05 14.01 10.72 13.86 10.25 12.96C9.89 12.24 10.25 11.45 11.08 11.34Z", accent: true, shape: "cut" },
  ],
});
