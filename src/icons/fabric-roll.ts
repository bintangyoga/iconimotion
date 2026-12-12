import { createIcon } from "../core/createIcon";

export const FabricRollIcon = /* @__PURE__ */ createIcon({
  name: "fabric-roll",
  category: "clothing",
  accent: "nudge-down",
  nodes: [
    { d: "M6.5 3.5h11a3.75 3.75 0 0 1 0 7.5h-11a3.75 3.75 0 0 1 0-7.5Z", shape: "solid" },
    { d: "M6.5 5.75a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M8.5 11v9.5c1.5-.9 2.75.6 4.25 0s2.75.6 4.25 0V11", accent: true, shape: "solid" },
  ],
});
