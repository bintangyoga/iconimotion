import { createIcon } from "../core/createIcon";

export const GarmentBagIcon = /* @__PURE__ */ createIcon({
  name: "garment-bag",
  category: "clothing",
  accent: "swing",
  nodes: [
    { d: "M12 8.25V7a2.25 2.25 0 1 0-2.25-2.25", accent: true },
    { d: "M8 8.25H16a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H8a3 3 0 0 1 -3 -3V11.25a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 11L12 18.5", shape: "cut" },
    { d: "M8.25 11H8.75a0.75 0.75 0 0 1 0.75 0.75V13.25a0.75 0.75 0 0 1 -0.75 0.75H8.25a0.75 0.75 0 0 1 -0.75 -0.75V11.75a0.75 0.75 0 0 1 0.75 -0.75Z", shape: "cut" },
  ],
});
