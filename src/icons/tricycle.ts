import { createIcon } from "../core/createIcon";

export const TricycleIcon = /* @__PURE__ */ createIcon({
  name: "tricycle",
  category: "baby",
  accent: "nudge-right",
  nodes: [
    { d: "M16.5 11.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9" },
    { d: "M16.5 16h.01" },
    { d: "M5.5 16.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4" },
    { d: "M5.5 18.5L8.95 13.33Q9.5 12.5 10.39 12.95L16.5 16" },
    { d: "M16.5 16L14.19 6.78Q14 6 13.2 6L11.5 6" },
    { d: "M7.5 10.5L11 10.5", accent: true },
    { d: "M9.5 10.5L9.5 12.5", accent: true },
  ],
});
