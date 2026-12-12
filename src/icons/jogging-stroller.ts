import { createIcon } from "../core/createIcon";

export const JoggingStrollerIcon = /* @__PURE__ */ createIcon({
  name: "jogging-stroller",
  category: "baby",
  accent: "nudge-right",
  nodes: [
    { d: "M3 4.5L4 4.5Q5 4.5 5.72 5.19L18.5 17.5" },
    { d: "M10 9.5L7 13.75" },
    { d: "M7.75 10.25a5.25 5.25 0 0 1 5.25-5.25h.5v5.25Z", accent: true, shape: "solid" },
    { d: "M6.5 14a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", shape: "solid" },
    { d: "M6.5 17.25h.01", shape: "cut" },
    { d: "M18.5 14.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "solid" },
    { d: "M18.5 17.5h.01", shape: "cut" },
  ],
});
