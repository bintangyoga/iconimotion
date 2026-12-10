import { createIcon } from "../core/createIcon";

export const UserLockIcon = /* @__PURE__ */ createIcon({
  name: "user-lock",
  category: "security",
  accent: "lift",
  nodes: [
    { d: "M3.5 20a6.5 6.5 0 0 1 13 0" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17 10H20.5a1.25 1.25 0 0 1 1.25 1.25V13.5a1.25 1.25 0 0 1 -1.25 1.25H17a1.25 1.25 0 0 1 -1.25 -1.25V11.25a1.25 1.25 0 0 1 1.25 -1.25Z", accent: true, shape: "solid" },
    { d: "M17.25 10V8.75a1.5 1.5 0 0 1 3 0V10", accent: true },
  ],
});
