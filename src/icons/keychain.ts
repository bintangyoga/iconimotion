import { createIcon } from "../core/createIcon";

export const KeychainIcon = /* @__PURE__ */ createIcon({
  name: "keychain",
  category: "security",
  accent: "swing",
  nodes: [
    { d: "M7.5 3.5a4 4 0 1 1 0 8a4 4 0 1 1 0 -8" },
    { d: "M13.75 10.75a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "solid" },
    { d: "M13.75 13.75h.01", accent: true, shape: "cut" },
    { d: "M15.9 15.9L20.5 20.5", accent: true },
    { d: "M18.5 18.5L20.5 16.5", accent: true },
  ],
});
