import { createIcon } from "../core/createIcon";

export const CodeReviewIcon = /* @__PURE__ */ createIcon({
  name: "code-review",
  category: "developer",
  accent: "pulse",
  nodes: [
    { d: "M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z", shape: "solid" },
    { d: "M10.25 8.5L9 9.89Q8 11 9 12.11L10.25 13.5", accent: true, shape: "cut" },
    { d: "M14.75 8.5L16 9.89Q17 11 16 12.11L14.75 13.5", accent: true, shape: "cut" },
  ],
});
