import { createIcon } from "../core/createIcon";

export const ShieldLockIcon = /* @__PURE__ */ createIcon({
  name: "shield-lock",
  category: "security",
  accent: "lift",
  nodes: [
    { d: "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z", shape: "solid" },
    { d: "M9.95 11.25H14.05a1.2 1.2 0 0 1 1.2 1.2V15.05a1.2 1.2 0 0 1 -1.2 1.2H9.95a1.2 1.2 0 0 1 -1.2 -1.2V12.45a1.2 1.2 0 0 1 1.2 -1.2Z", shape: "cut" },
    { d: "M10.25 11.25v-1a1.75 1.75 0 0 1 3.5 0v1", accent: true, shape: "cut" },
  ],
});
