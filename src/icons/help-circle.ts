import { createIcon } from "../core/createIcon";

export const HelpCircleIcon = /* @__PURE__ */ createIcon({
  name: "help-circle",
  category: "status",
  accent: "tilt",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6", accent: true, shape: "cut" },
    { d: "M12 17h.01", accent: true, shape: "cut" },
  ],
});
