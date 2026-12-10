import { createIcon } from "../core/createIcon";

export const PasskeyIcon = /* @__PURE__ */ createIcon({
  name: "passkey",
  category: "security",
  accent: "wiggle",
  nodes: [
    { d: "M9 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M3 20.5a6 6 0 0 1 11.5-2.4" },
    { d: "M17.5 8a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "solid" },
    { d: "M17.5 13L17.5 20Q17.5 20.5 18 20.5L19.25 20.5", accent: true },
    { d: "M17.5 17L19 17", accent: true },
  ],
});
