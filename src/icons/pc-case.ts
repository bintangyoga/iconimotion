import { createIcon } from "../core/createIcon";

export const PcCaseIcon = /* @__PURE__ */ createIcon({
  name: "pc-case",
  category: "devices",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M9 2.5H15a2.5 2.5 0 0 1 2.5 2.5V19a2.5 2.5 0 0 1 -2.5 2.5H9a2.5 2.5 0 0 1 -2.5 -2.5V5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M9.5 6.5L14.5 6.5", shape: "cut" },
    { d: "M9.5 9.75L14.5 9.75", shape: "cut" },
    { d: "M12 14a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
  ],
});
