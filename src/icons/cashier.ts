import { createIcon } from "../core/createIcon";

export const CashierIcon = /* @__PURE__ */ createIcon({
  name: "cashier",
  category: "commerce",
  accent: "nudge-up",
  nodes: [
    { d: "M7.5 3.75a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M3 14a4.5 4.5 0 0 1 9 0" },
    { d: "M4.5 14H19.5a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V16a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7 17.25L12 17.25", shape: "cut" },
    { d: "M15 3H19a1 1 0 0 1 1 1V5a1 1 0 0 1 -1 1H15a1 1 0 0 1 -1 -1V4a1 1 0 0 1 1 -1Z", accent: true, shape: "solid" },
    { d: "M17 6L17 9.25", accent: true },
    { d: "M15 9.25H19.5a1.25 1.25 0 0 1 1.25 1.25V12.75a1.25 1.25 0 0 1 -1.25 1.25H15a1.25 1.25 0 0 1 -1.25 -1.25V10.5a1.25 1.25 0 0 1 1.25 -1.25Z", accent: true, shape: "solid" },
    { d: "M16 11.75h.01", accent: true, shape: "cut" },
    { d: "M18.5 11.75h.01", accent: true, shape: "cut" },
  ],
});
