import { createIcon } from "../core/createIcon";

export const ShieldEyeIcon = /* @__PURE__ */ createIcon({
  name: "shield-eye",
  category: "security",
  accent: "blink",
  nodes: [
    { d: "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z", shape: "solid" },
    { d: "M7.5 11.5c1.2-2 2.7-3 4.5-3s3.3 1 4.5 3c-1.2 2-2.7 3-4.5 3s-3.3-1-4.5-3Z", accent: true, shape: "cut" },
    { d: "M12 11.5h.01", accent: true, shape: "cut" },
  ],
});
