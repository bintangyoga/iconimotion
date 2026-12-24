import { createIcon } from "../core/createIcon";

export const SecurityKeyIcon = /* @__PURE__ */ createIcon({
  name: "security-key",
  category: "security",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M3.5 9.75H6a1 1 0 0 1 1 1V13.25a1 1 0 0 1 -1 1H3.5a1 1 0 0 1 -1 -1V10.75a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M10 7.5H18.5a3 3 0 0 1 3 3V13.5a3 3 0 0 1 -3 3H10a3 3 0 0 1 -3 -3V10.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12.75 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
    { d: "M18 12h.01", shape: "cut" },
  ],
});
