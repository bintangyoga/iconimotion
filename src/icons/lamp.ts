import { createIcon } from "../core/createIcon";

export const LampIcon = /* @__PURE__ */ createIcon({
  name: "lamp",
  category: "household",
  accent: "swing",
  nodes: [
    { d: "M12 3.5L14.3 3.5Q15.5 3.5 16.01 4.59L18.49 9.91Q19 11 17.8 11L6.2 11Q5 11 5.51 9.91L7.99 4.59Q8.5 3.5 9.7 3.5Z", shape: "solid" },
    { d: "M12 11L12 20.5" },
    { d: "M8 20.5L16 20.5" },
    { d: "M15.5 11L15.5 14.5", accent: true },
    { d: "M15.5 16h.01", accent: true },
  ],
});
