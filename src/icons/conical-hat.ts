import { createIcon } from "../core/createIcon";

export const ConicalHatIcon = /* @__PURE__ */ createIcon({
  name: "conical-hat",
  category: "clothing",
  accent: "lift",
  nodes: [
    { d: "M12 4 2.5 15.5c3 1.5 6.25 2.25 9.5 2.25s6.5-.75 9.5-2.25Z", shape: "solid" },
    { d: "M12 4L9.25 16.9", accent: true, shape: "cut" },
    { d: "M12 4L14.75 16.9", accent: true, shape: "cut" },
    { d: "M8 17.25 9.5 21" },
    { d: "M16 17.25 14.5 21" },
  ],
});
