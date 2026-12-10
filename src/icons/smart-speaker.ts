import { createIcon } from "../core/createIcon";

export const SmartSpeakerIcon = /* @__PURE__ */ createIcon({
  name: "smart-speaker",
  category: "devices",
  accent: "pulse",
  nodes: [
    { d: "M12 3H12a5 5 0 0 1 5 5V16a5 5 0 0 1 -5 5H12a5 5 0 0 1 -5 -5V8a5 5 0 0 1 5 -5Z", shape: "solid" },
    { d: "M10 13h.01", shape: "cut" },
    { d: "M14 13h.01", shape: "cut" },
    { d: "M12 15.5h.01", shape: "cut" },
    { d: "M10 18h.01", shape: "cut" },
    { d: "M14 18h.01", shape: "cut" },
    { d: "M10 7.5L14 7.5", accent: true, shape: "cut" },
  ],
});
