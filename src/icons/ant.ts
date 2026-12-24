import { createIcon } from "../core/createIcon";

export const AntIcon = /* @__PURE__ */ createIcon({
  name: "ant",
  category: "nature",
  accent: "wiggle",
  amplitude: 2.4,
  nodes: [
    { d: "M12 4.25a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M12 8.5a1.75 2.25 0 1 1 0 4.5a1.75 2.25 0 1 1 0 -4.5", shape: "solid" },
    { d: "M12 13a3 3.75 0 1 1 0 7.5a3 3.75 0 1 1 0 -7.5", shape: "solid" },
    { d: "M10.5 9.75L7 7.5" },
    { d: "M10.25 11L6.5 12" },
    { d: "M10.5 12.25L7.5 16.5" },
    { d: "M13.5 9.75L17 7.5" },
    { d: "M13.75 11L17.5 12" },
    { d: "M13.5 12.25L16.5 16.5" },
    { d: "M11 4.5L9.25 2.75", accent: true },
    { d: "M13 4.5L14.75 2.75", accent: true },
  ],
});
