import { createIcon } from "../core/createIcon";

export const XylophoneIcon = /* @__PURE__ */ createIcon({
  name: "xylophone",
  category: "music",
  accent: "swing",
  nodes: [
    { d: "M7 9L5 20.5" },
    { d: "M17 9L19 20.5" },
    { d: "M5 11L19 11" },
    { d: "M4.25 14.75L19.75 14.75" },
    { d: "M3.5 18.5L20.5 18.5" },
    { d: "M9.5 8L15.5 4", accent: true },
    { d: "M17.4 2.35a1.4 1.4 0 1 1 0 2.8a1.4 1.4 0 1 1 0 -2.8", accent: true, shape: "solid" },
  ],
});
