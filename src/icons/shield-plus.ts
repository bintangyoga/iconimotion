import { createIcon } from "../core/createIcon";

export const ShieldPlusIcon = /* @__PURE__ */ createIcon({
  name: "shield-plus",
  category: "security",
  accent: "turn",
  nodes: [
    { d: "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z", shape: "solid" },
    { d: "M12 8.75L12 15.25", accent: true, shape: "cut" },
    { d: "M8.75 12L15.25 12", accent: true, shape: "cut" },
  ],
});
