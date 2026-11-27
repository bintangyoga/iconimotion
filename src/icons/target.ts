import { createIcon } from "../core/createIcon";

export const TargetIcon = /* @__PURE__ */ createIcon({
  name: "target",
  category: "dashboard",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 6.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", shape: "cut" },
    { d: "M12 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
  ],
});
