import { createIcon } from "../core/createIcon";

export const UltrasoundIcon = /* @__PURE__ */ createIcon({
  name: "ultrasound",
  category: "baby",
  accent: "pulse",
  nodes: [
    { d: "M6 3.5H18a2.5 2.5 0 0 1 2.5 2.5V14.5a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V6a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M12 6.5 7.5 13.5a7 7 0 0 0 9 0Z", shape: "cut" },
    { d: "M12 17L12 20.5" },
    { d: "M8.5 20.5L15.5 20.5" },
    { d: "M12 11.75h.01", accent: true, shape: "cut" },
  ],
});
