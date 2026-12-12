import { createIcon } from "../core/createIcon";

export const BabyShoeIcon = /* @__PURE__ */ createIcon({
  name: "baby-shoe",
  category: "baby",
  accent: "wiggle",
  nodes: [
    { d: "M4 9.5h4.5l1.5 3h5c2.75 0 5 1.75 5 4.25v1.75a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2Z", shape: "solid" },
    { d: "M4 17.75L20 17.75", shape: "cut" },
    { d: "M12.25 12.5L12.25 17.75", accent: true, shape: "cut" },
    { d: "M12.25 15h.01", accent: true },
  ],
});
