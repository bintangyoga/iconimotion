import { createIcon } from "../core/createIcon";

export const BabyBonnetIcon = /* @__PURE__ */ createIcon({
  name: "baby-bonnet",
  category: "baby",
  accent: "bounce",
  nodes: [
    { d: "M4.5 16V12a7.5 7.5 0 0 1 15 0v4h-2.25v-3.5a5.25 5.25 0 0 0-10.5 0V16Z", shape: "solid" },
    { d: "M12 10.5a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", shape: "solid" },
    { d: "M10.75 13.5h.01", shape: "cut" },
    { d: "M13.25 13.5h.01", shape: "cut" },
    { d: "M5.75 16L9.5 20", accent: true },
    { d: "M18.25 16L14.5 20", accent: true },
  ],
});
