import { createIcon } from "../core/createIcon";

export const AnemometerIcon = /* @__PURE__ */ createIcon({
  name: "anemometer",
  category: "weather",
  accent: "flip-x",
  nodes: [
    { d: "M5 7.5L19 7.5", accent: true },
    { d: "M2.75 7.5h4.5a2.25 2.25 0 0 1-4.5 0Z", accent: true, shape: "solid" },
    { d: "M16.75 7.5h4.5a2.25 2.25 0 0 0-4.5 0Z", accent: true, shape: "solid" },
    { d: "M12 6.25a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", shape: "solid" },
    { d: "M12 8.75L12 20.5" },
    { d: "M8.5 20.5L15.5 20.5" },
  ],
});
