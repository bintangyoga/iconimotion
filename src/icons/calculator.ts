import { createIcon } from "../core/createIcon";

export const CalculatorIcon = /* @__PURE__ */ createIcon({
  name: "calculator",
  category: "finance",
  accent: "pulse",
  nodes: [
    { d: "M8 3H16a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H8a3 3 0 0 1 -3 -3V6a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9 6H15a1 1 0 0 1 1 1V8.5a1 1 0 0 1 -1 1H9a1 1 0 0 1 -1 -1V7a1 1 0 0 1 1 -1Z", accent: true, shape: "cut" },
    { d: "M8.75 13h.01", shape: "cut" },
    { d: "M12 13h.01", shape: "cut" },
    { d: "M15.25 13h.01", shape: "cut" },
    { d: "M8.75 17h.01", shape: "cut" },
    { d: "M12 17h.01", shape: "cut" },
    { d: "M15.25 17h.01", shape: "cut" },
  ],
});
