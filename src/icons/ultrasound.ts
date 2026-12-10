import { createIcon } from "../core/createIcon";

export const UltrasoundIcon = /* @__PURE__ */ createIcon({
  name: "ultrasound",
  category: "baby",
  accent: "pulse",
  nodes: [
    { d: "M12 3.5 4 15.5a14.4 14.4 0 0 0 16 0Z", shape: "solid" },
    { d: "M12.75 8.5a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "cut" },
    { d: "M9.75 12.25a3.25 3.25 0 0 0 5.5 2.25", accent: true, shape: "cut" },
  ],
});
