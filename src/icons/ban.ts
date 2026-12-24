import { createIcon } from "../core/createIcon";

export const BanIcon = /* @__PURE__ */ createIcon({
  name: "ban",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M5.65 5.65L18.35 18.35", accent: true, shape: "cut" },
  ],
});
