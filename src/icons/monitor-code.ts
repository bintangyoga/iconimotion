import { createIcon } from "../core/createIcon";

export const MonitorCodeIcon = /* @__PURE__ */ createIcon({
  name: "monitor-code",
  category: "developer",
  accent: "pulse",
  nodes: [
    { d: "M6 4H18a3 3 0 0 1 3 3V13.5a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 16.5L12 20" },
    { d: "M8 20L16 20" },
    { d: "M10 7.75L8.94 9.08Q8 10.25 8.94 11.42L10 12.75", accent: true, shape: "cut" },
    { d: "M14 7.75L15.06 9.08Q16 10.25 15.06 11.42L14 12.75", accent: true, shape: "cut" },
  ],
});
