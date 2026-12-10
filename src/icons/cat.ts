import { createIcon } from "../core/createIcon";

export const CatIcon = /* @__PURE__ */ createIcon({
  name: "cat",
  category: "nature",
  accent: "blink",
  nodes: [
    { d: "M5 12V5.6a.8.8 0 0 1 1.3-.6l3.3 2.3h4.8l3.3-2.3a.8.8 0 0 1 1.3.6V12a7 7 0 0 1-14 0Z", shape: "solid" },
    { d: "M11 15.25L11.68 15.76Q12 16 12.32 15.76L13 15.25", shape: "cut" },
    { d: "M2.5 13.5L5.5 14" },
    { d: "M2.5 16.5L5.5 15.75" },
    { d: "M21.5 13.5L18.5 14" },
    { d: "M21.5 16.5L18.5 15.75" },
    { d: "M9.5 12h.01", accent: true, shape: "cut" },
    { d: "M14.5 12h.01", accent: true, shape: "cut" },
  ],
});
