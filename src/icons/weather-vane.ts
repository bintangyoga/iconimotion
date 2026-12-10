import { createIcon } from "../core/createIcon";

export const WeatherVaneIcon = /* @__PURE__ */ createIcon({
  name: "weather-vane",
  category: "weather",
  accent: "wiggle",
  nodes: [
    { d: "M7.5 6L19.5 6", accent: true },
    { d: "M16.5 3.5L18.35 5.04Q19.5 6 18.35 6.96L16.5 8.5", accent: true },
    { d: "M5.5 4.25L6.75 4.72Q7.5 5 7.5 5.8L7.5 6.2Q7.5 7 6.75 7.28L4.25 8.22Q3.5 8.5 3.5 7.7L3.5 4.3Q3.5 3.5 4.25 3.78Z", accent: true, shape: "solid" },
    { d: "M12 6L12 20.5" },
    { d: "M8.5 13L15.5 13" },
    { d: "M8.5 20.5L15.5 20.5" },
  ],
});
