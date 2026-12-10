import { createIcon } from "../core/createIcon";

export const ClipboardPasteIcon = /* @__PURE__ */ createIcon({
  name: "clipboard-paste",
  category: "actions",
  accent: "nudge-down",
  nodes: [
    { d: "M9 4.5L7 4.5Q5 4.5 5 6.5L5 18Q5 20.5 7.5 20.5L16.5 20.5Q19 20.5 19 18L19 6.5Q19 4.5 17 4.5L15 4.5", shape: "solid" },
    { d: "M10.25 3H13.75a1.25 1.25 0 0 1 1.25 1.25V5.25a1.25 1.25 0 0 1 -1.25 1.25H10.25a1.25 1.25 0 0 1 -1.25 -1.25V4.25a1.25 1.25 0 0 1 1.25 -1.25Z", shape: "inset" },
    { d: "M12 10L12 17", accent: true, shape: "cut" },
    { d: "M9 14L10.94 15.94Q12 17 13.06 15.94L15 14", accent: true, shape: "cut" },
  ],
});
