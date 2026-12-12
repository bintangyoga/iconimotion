import { createIcon } from "../core/createIcon";

export const ReturnPeriodIcon = /* @__PURE__ */ createIcon({
  name: "return-period",
  category: "marketplace",
  accent: "nudge-left",
  nodes: [
    { d: "M6.5 5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M3.5 9.5L20.5 9.5", shape: "cut" },
    { d: "M8 3L8 7" },
    { d: "M16 3L16 7" },
    { d: "M9 13h4.75a2.25 2.25 0 0 1 0 4.5H11", accent: true, shape: "cut" },
    { d: "M10.75 11.25L9.88 12.12Q9 13 9.88 13.88L10.75 14.75", accent: true, shape: "cut" },
  ],
});
