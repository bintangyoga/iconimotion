import { createIcon } from "../core/createIcon";

export const CpuIcon = /* @__PURE__ */ createIcon({
  name: "cpu",
  category: "devices",
  accent: "pulse",
  nodes: [
    { d: "M8.5 6H15.5a2.5 2.5 0 0 1 2.5 2.5V15.5a2.5 2.5 0 0 1 -2.5 2.5H8.5a2.5 2.5 0 0 1 -2.5 -2.5V8.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M10.5 9.5H13.5a1 1 0 0 1 1 1V13.5a1 1 0 0 1 -1 1H10.5a1 1 0 0 1 -1 -1V10.5a1 1 0 0 1 1 -1Z", accent: true, shape: "cut" },
    { d: "M9.5 3.5L9.5 6" },
    { d: "M9.5 18L9.5 20.5" },
    { d: "M14.5 3.5L14.5 6" },
    { d: "M14.5 18L14.5 20.5" },
    { d: "M3.5 9.5L6 9.5" },
    { d: "M18 9.5L20.5 9.5" },
    { d: "M3.5 14.5L6 14.5" },
    { d: "M18 14.5L20.5 14.5" },
  ],
});
