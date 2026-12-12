import { createIcon } from "../core/createIcon";

export const BanknoteCheckIcon = /* @__PURE__ */ createIcon({
  name: "banknote-check",
  category: "commerce",
  accent: "tilt",
  nodes: [
    { d: "M4.5 4.5H16.5a2 2 0 0 1 2 2V12.5a2 2 0 0 1 -2 2H4.5a2 2 0 0 1 -2 -2V6.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M10.5 7.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "cut" },
    { d: "M16 11.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
    { d: "M18.5 17.5L21 20", accent: true },
  ],
});
