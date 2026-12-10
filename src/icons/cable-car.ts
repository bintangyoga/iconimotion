import { createIcon } from "../core/createIcon";

export const CableCarIcon = /* @__PURE__ */ createIcon({
  name: "cable-car",
  category: "travel",
  accent: "swing",
  nodes: [
    { d: "M3 5L21 3.5" },
    { d: "M12 4.25L12 9", accent: true },
    { d: "M8.5 9H15.5a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H8.5a2.5 2.5 0 0 1 -2.5 -2.5V11.5a2.5 2.5 0 0 1 2.5 -2.5Z", accent: true, shape: "solid" },
    { d: "M6 13.5L18 13.5", accent: true, shape: "cut" },
    { d: "M12 9L12 13.5", accent: true, shape: "cut" },
  ],
});
