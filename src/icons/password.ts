import { createIcon } from "../core/createIcon";

export const PasswordIcon = /* @__PURE__ */ createIcon({
  name: "password",
  category: "security",
  accent: "pulse",
  nodes: [
    { d: "M5.5 7H18.5a3 3 0 0 1 3 3V14a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V10a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M6.75 11.3a0.7 0.7 0 1 1 0 1.4a0.7 0.7 0 1 1 0 -1.4", accent: true, shape: "cut" },
    { d: "M10.25 11.3a0.7 0.7 0 1 1 0 1.4a0.7 0.7 0 1 1 0 -1.4", accent: true, shape: "cut" },
    { d: "M13.75 11.3a0.7 0.7 0 1 1 0 1.4a0.7 0.7 0 1 1 0 -1.4", accent: true, shape: "cut" },
    { d: "M17.5 9.75L17.5 14.25", shape: "cut" },
  ],
});
