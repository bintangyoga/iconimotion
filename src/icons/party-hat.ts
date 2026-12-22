import { createIcon } from "../core/createIcon";

export const PartyHatIcon = /* @__PURE__ */ createIcon({
  name: "party-hat",
  category: "clothing",
  accent: "bounce",
  nodes: [
    { d: "M12 5.5 5.5 19.5c4.25 1.25 8.75 1.25 13 0Z", shape: "solid" },
    { d: "M12 2.6a1.4 1.4 0 1 1 0 2.8a1.4 1.4 0 1 1 0 -2.8", accent: true, shape: "solid" },
    { d: "M9.25 13.75L13.25 9.75", shape: "cut" },
    { d: "M8 18L15.25 12.5", shape: "cut" },
  ],
});
