import { createIcon } from "../core/createIcon";

export const UnlockIcon = /* @__PURE__ */ createIcon({
  name: "unlock",
  category: "security",
  accent: "lift",
  nodes: [
    { d: "M7.5 10.5H16.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H7.5a2.5 2.5 0 0 1 -2.5 -2.5V13a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M12 14.5L12 16.5", shape: "cut" },
    { d: "M8 10.5v-3a4 4 0 0 1 7.75-1.4", accent: true },
  ],
});
