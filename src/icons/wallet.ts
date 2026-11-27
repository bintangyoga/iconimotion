import { createIcon } from "../core/createIcon";

export const WalletIcon = /* @__PURE__ */ createIcon({
  name: "wallet",
  category: "finance",
  accent: "lift",
  nodes: [
    { d: "M6.5 6.5H17.5a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V9.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M5.5 6.6 15 3.9a1.6 1.6 0 0 1 2 1.5v1.1", accent: true },
    { d: "M20.5 11h-3.75a2.25 2.25 0 0 0 0 4.5h3.75", shape: "cut" },
    { d: "M16.75 13.25h.01", shape: "cut" },
  ],
});
