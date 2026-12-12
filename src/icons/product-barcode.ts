import { createIcon } from "../core/createIcon";

export const ProductBarcodeIcon = /* @__PURE__ */ createIcon({
  name: "product-barcode",
  category: "commerce",
  accent: "redraw",
  nodes: [
    { d: "M5.5 4.5H18.5a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V6.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3.5 9L20.5 9", shape: "cut" },
    { d: "M12 4.5L12 9", shape: "cut" },
    { d: "M8 12.75L8 17", accent: true, shape: "cut" },
    { d: "M10.25 12.75L10.25 17", accent: true, shape: "cut" },
    { d: "M12.25 12.75L12.25 17", accent: true, shape: "cut" },
    { d: "M15 12.75L15 17", accent: true, shape: "cut" },
    { d: "M16.75 12.75L16.75 17", accent: true, shape: "cut" },
  ],
});
