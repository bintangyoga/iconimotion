import { createIcon } from "../core/createIcon";

export const HumidifierIcon = /* @__PURE__ */ createIcon({
  name: "humidifier",
  category: "baby",
  accent: "nudge-up",
  nodes: [
    { d: "M6.5 20.5V15.5a5.5 5.5 0 0 1 11 0v5Z", shape: "solid" },
    { d: "M12 13.87C12.98 14.99 13.68 15.89 13.68 16.81A1.68 1.68 0 0 1 10.32 16.81C10.32 15.89 11.02 14.99 12 13.87Z", shape: "cut" },
    { d: "M10.1 8.26A1.71 1.71 0 0 1 9.87 4.84A2.28 2.28 0 0 1 14.28 4.69A1.79 1.79 0 0 1 14.09 8.26Z", accent: true, shape: "solid" },
  ],
});
