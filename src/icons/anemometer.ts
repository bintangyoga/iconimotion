import { createIcon } from "../core/createIcon";

export const AnemometerIcon = /* @__PURE__ */ createIcon({
  name: "anemometer",
  category: "weather",
  accent: "flip-x",
  nodes: [
    { d: "M5 7L19 7", accent: true },
    { d: "M2.5 7h5a2.5 2.5 0 0 1-5 0Z", accent: true, shape: "solid" },
    { d: "M16.5 7h5a2.5 2.5 0 0 1-5 0Z", accent: true, shape: "solid" },
    { d: "M12 7L12 20.5" },
    { d: "M8.5 20.5L15.5 20.5" },
  ],
});
