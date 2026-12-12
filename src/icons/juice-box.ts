import { createIcon } from "../core/createIcon";

export const JuiceBoxIcon = /* @__PURE__ */ createIcon({
  name: "juice-box",
  category: "baby",
  accent: "swing",
  nodes: [
    { d: "M8 8.5H15a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H8a2 2 0 0 1 -2 -2V10.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M11.5 12.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "cut" },
    { d: "M11.5 12.5L12.5 11.25", shape: "cut" },
    { d: "M14 8.5L14 4.5Q14 3.5 15 3.5L18 3.5", accent: true },
  ],
});
