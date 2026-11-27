import { createIcon } from "../core/createIcon";

export const BowlingIcon = /* @__PURE__ */ createIcon({
  name: "bowling",
  category: "sports",
  accent: "nudge-right",
  nodes: [
    { d: "M17 3a1.75 1.75 0 0 1 1.75 1.75c0 1.5-.75 2.25-.75 3.5 0 1.5 2 3.5 2 6.5 0 2.5-.8 4.8-1.3 6H15.3c-.5-1.2-1.3-3.5-1.3-6 0-3 2-5 2-6.5 0-1.25-.75-2-.75-3.5A1.75 1.75 0 0 1 17 3Z", shape: "solid" },
    { d: "M8 9.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", accent: true, shape: "solid" },
    { d: "M6.5 13h.01", accent: true, shape: "cut" },
    { d: "M9 12.25h.01", accent: true, shape: "cut" },
    { d: "M8.25 15h.01", accent: true, shape: "cut" },
  ],
});
