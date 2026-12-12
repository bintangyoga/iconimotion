import { createIcon } from "../core/createIcon";

export const SheetMaskIcon = /* @__PURE__ */ createIcon({
  name: "sheet-mask",
  category: "women",
  accent: "lift",
  nodes: [
    { d: "M12 3a7.5 9 0 1 1 0 18a7.5 9 0 1 1 0 -18", shape: "solid" },
    { d: "M7.5 10.5A2.5 2.5 0 0 1 10.5 10.5A2.5 2.5 0 0 1 7.5 10.5Z", shape: "cut" },
    { d: "M13.5 10.5A2.5 2.5 0 0 1 16.5 10.5A2.5 2.5 0 0 1 13.5 10.5Z", shape: "cut" },
    { d: "M12 11.5L12 13.25", shape: "cut" },
    { d: "M12 15.5a2 0.75 0 1 1 0 1.5a2 0.75 0 1 1 0 -1.5", accent: true, shape: "cut" },
  ],
});
