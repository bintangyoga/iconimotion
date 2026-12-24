import { createIcon } from "../core/createIcon";

export const FireplaceIcon = /* @__PURE__ */ createIcon({
  name: "fireplace",
  category: "household",
  accent: "wiggle",
  amplitude: 2.2,
  nodes: [
    { d: "M2.5 5L21.5 5" },
    { d: "M4.5 5L4.5 19.5Q4.5 20.5 5.5 20.5L18.5 20.5Q19.5 20.5 19.5 19.5L19.5 5" },
    { d: "M8 20.5V15a4 4 0 0 1 8 0v5.5Z", shape: "solid" },
    { d: "M12 19c-1.6 0-2.5-1-2.5-2.3 0-1.5 1.5-2.4 2.5-4 1 1.6 2.5 2.5 2.5 4 0 1.3-.9 2.3-2.5 2.3Z", accent: true, shape: "cut" },
  ],
});
