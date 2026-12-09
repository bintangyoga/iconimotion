import { createIcon } from "../core/createIcon";

export const ShowerIcon = /* @__PURE__ */ createIcon({
  name: "shower",
  category: "household",
  accent: "nudge-down",
  nodes: [
    { d: "M4.5 20.5V7.5a4 4 0 0 1 8 0v1" },
    { d: "M9 12a3.5 3.5 0 0 1 7 0Z", shape: "solid" },
    { d: "M10.5 15h.01", accent: true },
    { d: "M14.5 15h.01", accent: true },
    { d: "M12.5 16.5h.01", accent: true },
    { d: "M10.5 18.5h.01", accent: true },
    { d: "M14.5 18.5h.01", accent: true },
  ],
});
