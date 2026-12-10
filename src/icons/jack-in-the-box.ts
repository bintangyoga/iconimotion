import { createIcon } from "../core/createIcon";

export const JackInTheBoxIcon = /* @__PURE__ */ createIcon({
  name: "jack-in-the-box",
  category: "baby",
  accent: "bounce",
  nodes: [
    { d: "M7 13.5H17a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H7a2 2 0 0 1 -2 -2V15.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5 13.5L3.25 9.75" },
    { d: "M10.5 17L13.5 17", shape: "cut" },
    { d: "M12 13.5L10.04 12.52Q9.5 12.25 10.07 12.08L13.93 10.92Q14.5 10.75 13.93 10.58L10.07 9.42Q9.5 9.25 10.04 8.98L12 8", accent: true },
    { d: "M12 3a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
  ],
});
