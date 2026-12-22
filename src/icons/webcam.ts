import { createIcon } from "../core/createIcon";

export const WebcamIcon = /* @__PURE__ */ createIcon({
  name: "webcam",
  category: "devices",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M12 3a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M12 16L12 20.5" },
    { d: "M7.5 20.5L16.5 20.5" },
    { d: "M12 7a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "cut" },
  ],
});
