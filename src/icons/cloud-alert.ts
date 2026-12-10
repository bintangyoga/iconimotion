import { createIcon } from "../core/createIcon";

export const CloudAlertIcon = /* @__PURE__ */ createIcon({
  name: "cloud-alert",
  category: "weather",
  accent: "pulse",
  nodes: [
    { d: "M7 19a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.7 4.7 0 0 1-.5 9.4Z", shape: "solid" },
    { d: "M12 9.5L12 13.25", accent: true, shape: "cut" },
    { d: "M12 16.25h.01", accent: true, shape: "cut" },
  ],
});
