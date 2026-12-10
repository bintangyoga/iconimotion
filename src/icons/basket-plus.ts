import { createIcon } from "../core/createIcon";

export const BasketPlusIcon = /* @__PURE__ */ createIcon({
  name: "basket-plus",
  category: "commerce",
  accent: "turn",
  nodes: [
    { d: "M12 10L19 10Q20.5 10 20.19 11.47L18.81 18.03Q18.5 19.5 17 19.5L7 19.5Q5.5 19.5 5.19 18.03L3.81 11.47Q3.5 10 5 10Z", shape: "solid" },
    { d: "M7.5 10L10.5 4.5" },
    { d: "M16.5 10L13.5 4.5" },
    { d: "M12 12.25L12 17.25", accent: true, shape: "cut" },
    { d: "M9.5 14.75L14.5 14.75", accent: true, shape: "cut" },
  ],
});
