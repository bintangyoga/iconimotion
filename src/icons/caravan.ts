import { createIcon } from "../core/createIcon";

export const CaravanIcon = /* @__PURE__ */ createIcon({
  name: "caravan",
  category: "travel",
  accent: "nudge-right",
  nodes: [
    { d: "M6 5.5H15a3 3 0 0 1 3 3V14a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V8.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7 8.5H10a1 1 0 0 1 1 1V11a1 1 0 0 1 -1 1H7a1 1 0 0 1 -1 -1V9.5a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M14 9L14 17", shape: "cut" },
    { d: "M18 15L21 15" },
    { d: "M9.5 16a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
  ],
});
