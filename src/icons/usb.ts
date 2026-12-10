import { createIcon } from "../core/createIcon";

export const UsbIcon = /* @__PURE__ */ createIcon({
  name: "usb",
  category: "devices",
  accent: "nudge-up",
  nodes: [
    { d: "M12 6L12 17.5" },
    { d: "M12 17.5a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
    { d: "M12 16L7.31 13.77Q6.75 13.5 6.75 12.88L6.75 12.25" },
    { d: "M6.75 9.25a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "solid" },
    { d: "M12 13.5L16.91 11.16Q17.25 11 17.25 10.62L17.25 10.25" },
    { d: "M16.35 7.25H18.15a0.6 0.6 0 0 1 0.6 0.6V9.65a0.6 0.6 0 0 1 -0.6 0.6H16.35a0.6 0.6 0 0 1 -0.6 -0.6V7.85a0.6 0.6 0 0 1 0.6 -0.6Z", shape: "solid" },
    { d: "M9.75 5.5L10.94 4.31Q12 3.25 13.06 4.31L14.25 5.5", accent: true },
  ],
});
