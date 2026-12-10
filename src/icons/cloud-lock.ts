import { createIcon } from "../core/createIcon";

export const CloudLockIcon = /* @__PURE__ */ createIcon({
  name: "cloud-lock",
  category: "security",
  accent: "lift",
  nodes: [
    { d: "M7.25 19H7a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.7 4.7 0 0 1-.5 9.4h-.75", shape: "solid" },
    { d: "M10.5 14.75H13.5a1.25 1.25 0 0 1 1.25 1.25V18.5a1.25 1.25 0 0 1 -1.25 1.25H10.5a1.25 1.25 0 0 1 -1.25 -1.25V16a1.25 1.25 0 0 1 1.25 -1.25Z", accent: true, shape: "inset" },
    { d: "M10.5 14.75v-1.25a1.5 1.5 0 0 1 3 0v1.25", accent: true, shape: "cut" },
  ],
});
