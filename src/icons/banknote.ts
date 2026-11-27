import { createIcon } from "../core/createIcon";

export const BanknoteIcon = /* @__PURE__ */ createIcon({
  name: "banknote",
  category: "finance",
  accent: "tilt",
  nodes: [
    { d: "M5 6H19a2.5 2.5 0 0 1 2.5 2.5V15.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V8.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M12 9.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "cut" },
    { d: "M6 12h.01", shape: "cut" },
    { d: "M18 12h.01", shape: "cut" },
  ],
});
