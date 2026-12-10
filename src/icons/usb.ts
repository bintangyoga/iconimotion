import { createIcon } from "../core/createIcon";

export const UsbIcon = /* @__PURE__ */ createIcon({
  name: "usb",
  category: "devices",
  accent: "nudge-up",
  nodes: [
    { d: "M12 4L12 17" },
    { d: "M12 17a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
    { d: "M12 15L8.44 12.62Q7.5 12 7.5 10.88L7.5 9.75" },
    { d: "M7.5 6.75a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "solid" },
    { d: "M12 12.5L15.74 10.42Q16.5 10 16.5 9.12L16.5 8.25" },
    { d: "M15.6 5.25H17.4a0.6 0.6 0 0 1 0.6 0.6V7.65a0.6 0.6 0 0 1 -0.6 0.6H15.6a0.6 0.6 0 0 1 -0.6 -0.6V5.85a0.6 0.6 0 0 1 0.6 -0.6Z", shape: "solid" },
    { d: "M9.75 6L11 4.61Q12 3.5 13 4.61L14.25 6", accent: true },
  ],
});
