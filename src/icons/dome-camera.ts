import { createIcon } from "../core/createIcon";

export const DomeCameraIcon = /* @__PURE__ */ createIcon({
  name: "dome-camera",
  category: "security",
  accent: "blink",
  nodes: [
    { d: "M4.5 4H19.5a1.5 1.5 0 0 1 1.5 1.5V6.5a1.5 1.5 0 0 1 -1.5 1.5H4.5a1.5 1.5 0 0 1 -1.5 -1.5V5.5a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "solid" },
    { d: "M5.5 8v2.5a6.5 6.5 0 0 0 13 0V8", shape: "solid" },
    { d: "M12 9.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "cut" },
  ],
});
