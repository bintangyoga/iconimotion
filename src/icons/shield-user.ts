import { createIcon } from "../core/createIcon";

export const ShieldUserIcon = /* @__PURE__ */ createIcon({
  name: "shield-user",
  category: "security",
  accent: "lift",
  nodes: [
    { d: "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z", shape: "solid" },
    { d: "M12 7.5a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "cut" },
    { d: "M8.25 16.75a3.75 3.75 0 0 1 7.5 0", accent: true, shape: "cut" },
  ],
});
