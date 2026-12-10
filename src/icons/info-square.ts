import { createIcon } from "../core/createIcon";

export const InfoSquareIcon = /* @__PURE__ */ createIcon({
  name: "info-square",
  category: "status",
  accent: "lift",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 7.75h.01", accent: true, shape: "cut" },
    { d: "M12 11L12 16.5", accent: true, shape: "cut" },
  ],
});
