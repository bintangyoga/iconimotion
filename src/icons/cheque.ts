import { createIcon } from "../core/createIcon";

export const ChequeIcon = /* @__PURE__ */ createIcon({
  name: "cheque",
  category: "finance",
  accent: "redraw",
  nodes: [
    { d: "M5 6H19a2.5 2.5 0 0 1 2.5 2.5V15.5a2.5 2.5 0 0 1 -2.5 2.5H5a2.5 2.5 0 0 1 -2.5 -2.5V8.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M5.5 10L12.5 10", shape: "cut" },
    { d: "M5.5 14.5L9 14.5", shape: "cut" },
    { d: "M12.5 15c1-1.6 1.8-1.6 2.2-.4s1.2 1.2 2-.2 1.6-1.2 2 .1", accent: true, shape: "cut" },
  ],
});
