import { createIcon } from "../core/createIcon";

export const UsbDriveIcon = /* @__PURE__ */ createIcon({
  name: "usb-drive",
  category: "devices",
  accent: "lift",
  nodes: [
    { d: "M9 8.5L9 4Q9 3 10 3L14 3Q15 3 15 4L15 8.5" },
    { d: "M11 5.75L13 5.75" },
    { d: "M9.5 8.5H14.5a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H9.5a3 3 0 0 1 -3 -3V11.5a3 3 0 0 1 3 -3Z", accent: true, shape: "solid" },
    { d: "M10 16.5L14 16.5", accent: true, shape: "cut" },
  ],
});
