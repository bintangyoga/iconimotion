import { createIcon } from "../core/createIcon";

export const OtpIcon = /* @__PURE__ */ createIcon({
  name: "otp",
  category: "security",
  accent: "pulse",
  amplitude: 2.2,
  nodes: [
    { d: "M13.5 5.5a3 3 0 0 0-3-3H6a3 3 0 0 0-3 3v13a3 3 0 0 0 3 3h4.5a3 3 0 0 0 3-3v-1" },
    { d: "M6.75 18L9.25 18" },
    { d: "M12 7.5H19a2.5 2.5 0 0 1 2.5 2.5V13a2.5 2.5 0 0 1 -2.5 2.5H12a2.5 2.5 0 0 1 -2.5 -2.5V10a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M12.75 11.5h.01", accent: true, shape: "cut" },
    { d: "M15.5 11.5h.01", accent: true, shape: "cut" },
    { d: "M18.25 11.5h.01", accent: true, shape: "cut" },
  ],
});
