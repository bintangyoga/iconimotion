import { createIcon } from "../core/createIcon";

export const PowerSocketIcon = /* @__PURE__ */ createIcon({
  name: "power-socket",
  category: "household",
  accent: "pulse",
  nodes: [
    { d: "M7.5 3.5H16.5a4 4 0 0 1 4 4V16.5a4 4 0 0 1 -4 4H7.5a4 4 0 0 1 -4 -4V7.5a4 4 0 0 1 4 -4Z", shape: "solid" },
    { d: "M12 6.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0 -11", shape: "cut" },
    { d: "M9.75 12h.01", accent: true, shape: "cut" },
    { d: "M14.25 12h.01", accent: true, shape: "cut" },
  ],
});
