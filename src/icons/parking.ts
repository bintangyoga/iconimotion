import { createIcon } from "../core/createIcon";

export const ParkingIcon = /* @__PURE__ */ createIcon({
  name: "parking",
  category: "travel",
  accent: "pulse",
  nodes: [
    { d: "M7 4H17a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H7a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M10 16.5v-9h3a3 3 0 0 1 0 6h-3", accent: true, shape: "cut" },
  ],
});
