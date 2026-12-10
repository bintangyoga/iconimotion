import { createIcon } from "../core/createIcon";

export const ToasterIcon = /* @__PURE__ */ createIcon({
  name: "toaster",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M6.5 9.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V12.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M15.5 13.5L17.5 13.5", shape: "cut" },
    { d: "M6.5 10V5.5A1.5 1.5 0 0 1 8 4h2a1.5 1.5 0 0 1 1.5 1.5V10", accent: true },
    { d: "M12.5 10V5.5A1.5 1.5 0 0 1 14 4h2a1.5 1.5 0 0 1 1.5 1.5V10", accent: true },
  ],
});
