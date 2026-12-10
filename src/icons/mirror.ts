import { createIcon } from "../core/createIcon";

export const MirrorIcon = /* @__PURE__ */ createIcon({
  name: "mirror",
  category: "household",
  accent: "pulse",
  nodes: [
    { d: "M12 2.5a6 7.5 0 1 1 0 15a6 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M12 17.5L12 20.5" },
    { d: "M8.5 20.5L15.5 20.5" },
    { d: "M9 9L11 6.5", accent: true, shape: "cut" },
    { d: "M9.25 12.5L13.5 7.25", accent: true, shape: "cut" },
  ],
});
