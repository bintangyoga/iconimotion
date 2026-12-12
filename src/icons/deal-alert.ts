import { createIcon } from "../core/createIcon";

export const DealAlertIcon = /* @__PURE__ */ createIcon({
  name: "deal-alert",
  category: "marketplace",
  accent: "swing",
  nodes: [
    { d: "M12 3.5L12 5" },
    { d: "M6 11a6 6 0 0 1 12 0v4.5l1.2 1.6a.6.6 0 0 1-.5 1H5.3a.6.6 0 0 1-.5-1L6 15.5Z", shape: "solid" },
    { d: "M10 20.5a2 2 0 0 0 4 0" },
    { d: "M14 9.75L10 14.75", accent: true, shape: "cut" },
    { d: "M10.25 10h.01", accent: true, shape: "cut" },
    { d: "M13.75 14.5h.01", accent: true, shape: "cut" },
  ],
});
