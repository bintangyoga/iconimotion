import { createIcon } from "../core/createIcon";

export const AlertSquareIcon = /* @__PURE__ */ createIcon({
  name: "alert-square",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 7.5L12 12.5", accent: true, shape: "cut" },
    { d: "M12 16.25h.01", accent: true, shape: "cut" },
  ],
});
