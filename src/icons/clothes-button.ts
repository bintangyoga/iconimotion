import { createIcon } from "../core/createIcon";

export const ClothesButtonIcon = /* @__PURE__ */ createIcon({
  name: "clothes-button",
  category: "clothing",
  accent: "spin",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 6a6 6 0 1 1 0 12a6 6 0 1 1 0 -12", shape: "cut" },
    { d: "M10.25 10.25h.01", accent: true, shape: "cut" },
    { d: "M13.75 10.25h.01", accent: true, shape: "cut" },
    { d: "M10.25 13.75h.01", accent: true, shape: "cut" },
    { d: "M13.75 13.75h.01", accent: true, shape: "cut" },
  ],
});
