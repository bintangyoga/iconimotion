import { createIcon } from "../core/createIcon";

export const DeliveryEtaIcon = /* @__PURE__ */ createIcon({
  name: "delivery-eta",
  category: "marketplace",
  accent: "hand",
  pivot: [12, 10],
  nodes: [
    { d: "M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z", shape: "solid" },
    { d: "M12 6.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "cut" },
    { d: "M12 8.25L12 9.5Q12 10 12.43 10.26L13.25 10.75", accent: true, shape: "cut" },
  ],
});
