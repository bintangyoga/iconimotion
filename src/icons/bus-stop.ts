import { createIcon } from "../core/createIcon";

export const BusStopIcon = /* @__PURE__ */ createIcon({
  name: "bus-stop",
  category: "travel",
  accent: "lift",
  nodes: [
    { d: "M6 7H10a2.5 2.5 0 0 1 2.5 2.5V15a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V9.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M3.5 12L12.5 12", shape: "cut" },
    { d: "M6 17.5L6 20" },
    { d: "M10 17.5L10 20" },
    { d: "M17.5 10.5L17.5 21" },
    { d: "M17.5 3.25a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", accent: true, shape: "solid" },
  ],
});
