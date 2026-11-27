import { createIcon } from "../core/createIcon";

export const ShipIcon = /* @__PURE__ */ createIcon({
  name: "ship",
  category: "commerce",
  accent: "wiggle",
  nodes: [
    { d: "M3.5 14h17l-2.2 4.4a2 2 0 0 1-1.8 1.1H7.5a2 2 0 0 1-1.8-1.1Z", shape: "solid" },
    { d: "M6.5 14L6.5 11Q6.5 9.5 8 9.5L16 9.5Q17.5 9.5 17.5 11L17.5 14", shape: "solid" },
    { d: "M12 9.5L12 4" },
    { d: "M14 4.8L15.44 5.38Q16 5.6 15.44 5.82L12.56 6.98Q12 7.2 12 6.6L12 4.6Q12 4 12.56 4.22Z", fillable: true, shape: "solid" },
  ],
});
