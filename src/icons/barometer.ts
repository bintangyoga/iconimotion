import { createIcon } from "../core/createIcon";

export const BarometerIcon = /* @__PURE__ */ createIcon({
  name: "barometer",
  category: "weather",
  accent: "needle",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M7.02 9.12h.01", shape: "cut" },
    { d: "M9.13 7.02h.01", shape: "cut" },
    { d: "M12 6.25h.01", shape: "cut" },
    { d: "M14.88 7.02h.01", shape: "cut" },
    { d: "M16.98 9.12h.01", shape: "cut" },
    { d: "M12 12L15 8.25", accent: true, shape: "cut" },
    { d: "M12 10.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", shape: "cut" },
    { d: "M9 16.5L15 16.5", shape: "cut" },
  ],
});
