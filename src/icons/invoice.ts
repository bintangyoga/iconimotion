import { createIcon } from "../core/createIcon";

export const InvoiceIcon = /* @__PURE__ */ createIcon({
  name: "invoice",
  category: "finance",
  accent: "redraw",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M8 12.5L11 12.5", accent: true, shape: "cut" },
    { d: "M14 12.5L16 12.5", accent: true, shape: "cut" },
    { d: "M8 16.5L16 16.5", accent: true, shape: "cut" },
  ],
});
