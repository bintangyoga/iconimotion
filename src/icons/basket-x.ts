import { createIcon } from "../core/createIcon";

export const BasketXIcon = /* @__PURE__ */ createIcon({
  name: "basket-x",
  category: "commerce",
  accent: "turn",
  nodes: [
    { d: "M12 10L19 10Q20.5 10 20.19 11.47L18.81 18.03Q18.5 19.5 17 19.5L7 19.5Q5.5 19.5 5.19 18.03L3.81 11.47Q3.5 10 5 10Z", shape: "solid" },
    { d: "M7.5 10L10.5 4.5" },
    { d: "M16.5 10L13.5 4.5" },
    { d: "M9.75 12.5L14.25 17", accent: true, shape: "cut" },
    { d: "M14.25 12.5L9.75 17", accent: true, shape: "cut" },
  ],
});
