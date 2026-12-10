import { createIcon } from "../core/createIcon";

export const HomeWifiIcon = /* @__PURE__ */ createIcon({
  name: "home-wifi",
  category: "household",
  accent: "pulse",
  nodes: [
    { d: "M5.5 10L5.5 17.5Q5.5 19.5 7.5 19.5L16.5 19.5Q18.5 19.5 18.5 17.5L18.5 10", shape: "solid" },
    { d: "M3.5 11.5L10.84 5.45Q12 4.5 13.16 5.45L20.5 11.5" },
    { d: "M12 17h.01", accent: true, shape: "cut" },
    { d: "M10.06 15.06A2.75 2.75 0 0 1 13.94 15.06", accent: true, shape: "cut" },
    { d: "M8.63 12.98A5.25 5.25 0 0 1 15.37 12.98", accent: true, shape: "cut" },
  ],
});
