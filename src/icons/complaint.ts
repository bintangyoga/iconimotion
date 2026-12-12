import { createIcon } from "../core/createIcon";

export const ComplaintIcon = /* @__PURE__ */ createIcon({
  name: "complaint",
  category: "marketplace",
  accent: "wiggle",
  nodes: [
    { d: "M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z", shape: "solid" },
    { d: "M9.5 14.25a3.5 3.5 0 0 1 5 0", shape: "cut" },
    { d: "M9.5 9.5h.01", accent: true, shape: "cut" },
    { d: "M14.5 9.5h.01", accent: true, shape: "cut" },
  ],
});
