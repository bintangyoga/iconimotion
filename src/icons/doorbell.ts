import { createIcon } from "../core/createIcon";

export const DoorbellIcon = /* @__PURE__ */ createIcon({
  name: "doorbell",
  category: "household",
  accent: "pulse",
  nodes: [
    { d: "M12 3H12a3.5 3.5 0 0 1 3.5 3.5V17.5a3.5 3.5 0 0 1 -3.5 3.5H12a3.5 3.5 0 0 1 -3.5 -3.5V6.5a3.5 3.5 0 0 1 3.5 -3.5Z", shape: "solid" },
    { d: "M12 12.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
    { d: "M11 7.5L13 7.5", shape: "cut" },
    { d: "M18.5 10.75A7.5 7.5 0 0 1 18.5 18.25", accent: true },
    { d: "M5.5 18.25A7.5 7.5 0 0 1 5.5 10.75", accent: true },
  ],
});
