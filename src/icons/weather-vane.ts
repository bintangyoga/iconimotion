import { createIcon } from "../core/createIcon";

export const WeatherVaneIcon = /* @__PURE__ */ createIcon({
  name: "weather-vane",
  category: "weather",
  accent: "wiggle",
  nodes: [
    { d: "M4 6L19.5 6", accent: true },
    { d: "M16.5 3.5L18.35 5.04Q19.5 6 18.35 6.96L16.5 8.5", accent: true },
    { d: "M3.5 3.5L4.94 4.94Q6 6 4.94 7.06L3.5 8.5", accent: true },
    { d: "M12 6L12 20.5" },
    { d: "M7 13L17 13" },
    { d: "M8.5 20.5L15.5 20.5" },
  ],
});
