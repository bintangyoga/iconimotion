import { createIcon } from "../core/createIcon";

export const CheckupDateIcon = /* @__PURE__ */ createIcon({
  name: "checkup-date",
  category: "baby",
  accent: "lift",
  nodes: [
    { d: "M7 5.5H17a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H7a3 3 0 0 1 -3 -3V8.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M4 10L20 10", shape: "cut" },
    { d: "M8.5 3.5L8.5 7.5" },
    { d: "M15.5 3.5L15.5 7.5" },
    { d: "M12 12.5a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", accent: true, shape: "cut" },
    { d: "M11 15.25h.01", accent: true, shape: "cut" },
    { d: "M13 15.25h.01", accent: true, shape: "cut" },
  ],
});
