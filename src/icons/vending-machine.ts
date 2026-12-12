import { createIcon } from "../core/createIcon";

export const VendingMachineIcon = /* @__PURE__ */ createIcon({
  name: "vending-machine",
  category: "commerce",
  accent: "nudge-down",
  nodes: [
    { d: "M6.5 2.5H17.5a2 2 0 0 1 2 2V19.5a2 2 0 0 1 -2 2H6.5a2 2 0 0 1 -2 -2V4.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7.75 4.75H12.75a1 1 0 0 1 1 1V14.75a1 1 0 0 1 -1 1H7.75a1 1 0 0 1 -1 -1V5.75a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M6.75 8.5L13.75 8.5", shape: "cut" },
    { d: "M6.75 12L13.75 12", shape: "cut" },
    { d: "M16.75 6h.01", shape: "cut" },
    { d: "M16.75 8.75h.01", shape: "cut" },
    { d: "M16.75 11.5L16.75 13.25", shape: "cut" },
    { d: "M7.5 18.5L13 18.5", accent: true, shape: "cut" },
  ],
});
