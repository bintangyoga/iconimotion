import { createIcon } from "../core/createIcon";

export const CabinetLockIcon = /* @__PURE__ */ createIcon({
  name: "cabinet-lock",
  category: "baby",
  accent: "wiggle",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 3.5L12 20.5", shape: "cut" },
    { d: "M9.5 12.5h.01", shape: "cut" },
    { d: "M14.5 12.5h.01", shape: "cut" },
    { d: "M9.5 12.5V9.25a2.5 2.5 0 0 1 5 0v3.25", accent: true, shape: "cut" },
  ],
});
