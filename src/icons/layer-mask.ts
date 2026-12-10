import { createIcon } from "../core/createIcon";

export const LayerMaskIcon = /* @__PURE__ */ createIcon({
  name: "layer-mask",
  category: "design",
  accent: "pulse",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 7.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0 -9", accent: true, shape: "hole" },
  ],
});
