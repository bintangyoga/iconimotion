import { createIcon } from "../core/createIcon";

export const ThermometerIcon = /* @__PURE__ */ createIcon({
  name: "thermometer",
  category: "weather",
  accent: "lift",
  nodes: [
    { d: "M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0Z", shape: "solid" },
    { d: "M12 10L12 16", accent: true, shape: "cut" },
  ],
});
