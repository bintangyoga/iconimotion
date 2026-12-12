import { createIcon } from "../core/createIcon";

export const FacialIcon = /* @__PURE__ */ createIcon({
  name: "facial",
  category: "women",
  accent: "blink",
  nodes: [
    { d: "M12 5.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M4.75 10.75C4.75 6.25 8 3.25 12 3.25s7.25 3 7.25 7.5c-2.25-1.5-4.5-2.25-7.25-2.25S7 9.25 4.75 10.75Z", shape: "solid" },
    { d: "M9 11.25a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "cut" },
    { d: "M15 11.25a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "cut" },
    { d: "M10.25 17.25c1 .75 2.5.75 3.5 0", shape: "cut" },
  ],
});
