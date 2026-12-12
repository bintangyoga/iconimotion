import { createIcon } from "../core/createIcon";

export const StoreShutterIcon = /* @__PURE__ */ createIcon({
  name: "store-shutter",
  category: "commerce",
  accent: "nudge-down",
  nodes: [
    { d: "M3.5 9L4.68 5.45Q5 4.5 6 4.5L18 4.5Q19 4.5 19.32 5.45L20.5 9" },
    { d: "M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", shape: "solid" },
    { d: "M5 12L5 18Q5 20 7 20L17 20Q19 20 19 18L19 12", shape: "solid" },
    { d: "M7.75 20L7.75 13.8Q7.75 13 8.55 13L15.45 13Q16.25 13 16.25 13.8L16.25 20", accent: true, shape: "cut" },
    { d: "M7.75 15.5L16.25 15.5", accent: true, shape: "cut" },
    { d: "M7.75 18L16.25 18", accent: true, shape: "cut" },
  ],
});
