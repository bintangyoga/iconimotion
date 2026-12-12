import { createIcon } from "../core/createIcon";

export const HangingScaleIcon = /* @__PURE__ */ createIcon({
  name: "hanging-scale",
  category: "commerce",
  accent: "swing",
  nodes: [
    { d: "M12 2.75L12 5.5" },
    { d: "M12 5.5a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", accent: true, shape: "solid" },
    { d: "M12 9.5L13.75 7.75", accent: true, shape: "cut" },
    { d: "M12 13.5L12 15", accent: true },
    { d: "M12 15L6.5 18", accent: true },
    { d: "M12 15L17.5 18", accent: true },
    { d: "M4 18h16a3 3 0 0 1-3 2.75H7A3 3 0 0 1 4 18Z", accent: true, shape: "solid" },
  ],
});
