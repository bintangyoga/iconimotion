import { createIcon } from "../core/createIcon";

export const HighTopIcon = /* @__PURE__ */ createIcon({
  name: "high-top",
  category: "clothing",
  accent: "nudge-right",
  nodes: [
    { d: "M4.5 3.5h5.25l.5 7.25 6.75 2.5a4 4 0 0 1 2.5 3.75V17a2 2 0 0 1-2 2H6.5a2 2 0 0 1-2-2Z", shape: "solid" },
    { d: "M4.5 15.75L19.5 15.75", shape: "cut" },
    { d: "M7.25 9.75a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "cut" },
    { d: "M7 6L8.75 6", shape: "cut" },
    { d: "M7 8.25L8.75 8.25", shape: "cut" },
  ],
});
