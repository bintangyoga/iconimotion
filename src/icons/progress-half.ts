import { createIcon } from "../core/createIcon";

export const ProgressHalfIcon = /* @__PURE__ */ createIcon({
  name: "progress-half",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 6.5A5.5 5.5 0 0 1 12 17.5Z", accent: true, shape: "cut" },
  ],
});
