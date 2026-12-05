import { createIcon } from "../core/createIcon";

export const PizzaIcon = /* @__PURE__ */ createIcon({
  name: "pizza",
  category: "food",
  accent: "pop",
  nodes: [
    { d: "M3.5 6.3Q12 1.8 20.5 6.3L12 21Z", shape: "solid" },
    { d: "M5.4 9.3Q12 5.8 18.6 9.3", shape: "cut" },
    { d: "M9.8 11a1.3 1.3 0 1 1 0 2.6a1.3 1.3 0 1 1 0 -2.6", shape: "hole" },
    { d: "M14.2 10.9a1.2 1.2 0 1 1 0 2.4a1.2 1.2 0 1 1 0 -2.4", shape: "hole" },
    { d: "M12 15.1a1.1 1.1 0 1 1 0 2.2a1.1 1.1 0 1 1 0 -2.2", shape: "hole" },
  ],
});
