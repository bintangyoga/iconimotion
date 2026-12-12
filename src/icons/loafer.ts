import { createIcon } from "../core/createIcon";

export const LoaferIcon = /* @__PURE__ */ createIcon({
  name: "loafer",
  category: "clothing",
  accent: "nudge-right",
  nodes: [
    { d: "M3.5 18.5V12c2.75 1.75 6.25 1.75 8.75 0l5 1.75a4.5 4.5 0 0 1 3.25 4.25v.5Z", shape: "solid" },
    { d: "M3.5 16.5L20.5 16.5", shape: "cut" },
    { d: "M13.25 13.25L14.5 16.25", accent: true, shape: "cut" },
  ],
});
