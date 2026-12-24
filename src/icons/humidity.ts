import { createIcon } from "../core/createIcon";

export const HumidityIcon = /* @__PURE__ */ createIcon({
  name: "humidity",
  category: "weather",
  accent: "nudge-down",
  amplitude: 1.3,
  nodes: [
    { d: "M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z", shape: "solid" },
    { d: "M14.25 11.75L9.75 17.25", shape: "cut" },
    { d: "M9.75 12h.01", shape: "cut" },
    { d: "M14.25 17h.01", shape: "cut" },
  ],
});
