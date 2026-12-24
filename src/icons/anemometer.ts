import { createIcon } from "../core/createIcon";

export const AnemometerIcon = /* @__PURE__ */ createIcon({
  name: "anemometer",
  category: "weather",
  accent: "flip-x",
  nodes: [
    { d: "M5.75 7L18.25 7", accent: true },
    { d: "M5.75 4V10A3 3 0 0 1 5.75 4Z", accent: true, shape: "solid" },
    { d: "M21.25 4V10A3 3 0 0 1 21.25 4Z", accent: true, shape: "solid" },
    { d: "M12 5.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", shape: "solid" },
    { d: "M12 8.25L12 20.75" },
    { d: "M8.5 20.75L15.5 20.75" },
  ],
});
