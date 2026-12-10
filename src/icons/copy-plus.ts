import { createIcon } from "../core/createIcon";

export const CopyPlusIcon = /* @__PURE__ */ createIcon({
  name: "copy-plus",
  category: "actions",
  accent: "turn",
  nodes: [
    { d: "M8.5 15.5L6.25 15.5Q4 15.5 4 13.25L4 6.5Q4 4 6.5 4L13.25 4Q15.5 4 15.5 6.25L15.5 8.5" },
    { d: "M11 8.5H17.5a2.5 2.5 0 0 1 2.5 2.5V17.5a2.5 2.5 0 0 1 -2.5 2.5H11a2.5 2.5 0 0 1 -2.5 -2.5V11a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M14.25 11.5L14.25 17", accent: true, shape: "cut" },
    { d: "M11.5 14.25L17 14.25", accent: true, shape: "cut" },
  ],
});
