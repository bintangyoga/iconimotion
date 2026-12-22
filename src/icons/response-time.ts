import { createIcon } from "../core/createIcon";

export const ResponseTimeIcon = /* @__PURE__ */ createIcon({
  name: "response-time",
  category: "marketplace",
  accent: "hand",
  pivot: [12.5, 11],
  nodes: [
    { d: "M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z", shape: "solid" },
    { d: "M12.5 7.25a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "cut" },
    { d: "M12.5 9.25L12.5 10.5Q12.5 11 12.93 11.26L13.75 11.75", accent: true, shape: "cut" },
  ],
});
