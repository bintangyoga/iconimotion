import { createIcon } from "../core/createIcon";

export const HandSanitizerIcon = /* @__PURE__ */ createIcon({
  name: "hand-sanitizer",
  category: "health",
  accent: "nudge-down",
  nodes: [
    { d: "M10.5 7.5H13.5a1 1 0 0 1 1 1V9a1 1 0 0 1 -1 1H10.5a1 1 0 0 1 -1 -1V8.5a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M9 10H15a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H9a2.5 2.5 0 0 1 -2.5 -2.5V12.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M12 12.75c1.3 1.5 2 2.5 2 3.4a2 2 0 0 1-4 0c0-.9.7-1.9 2-3.4Z", shape: "cut" },
    { d: "M12 7.5L12 4", accent: true },
    { d: "M9 4L14.2 4Q15 4 15.64 4.48L17 5.5", accent: true },
  ],
});
