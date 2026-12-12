import { createIcon } from "../core/createIcon";

export const SleepingSignIcon = /* @__PURE__ */ createIcon({
  name: "sleeping-sign",
  category: "baby",
  accent: "swing",
  nodes: [
    { d: "M12 3.5h.01" },
    { d: "M5 11L11.64 4.6Q12 4.25 12.36 4.6L19 11", accent: true },
    { d: "M5.5 11H18.5a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V13.5a2.5 2.5 0 0 1 2.5 -2.5Z", accent: true, shape: "solid" },
    { d: "M10.4 16.5A2.4 2.4 0 1 1 7.25 13.35A1.95 1.95 0 0 0 10.4 16.5Z", accent: true, shape: "cut" },
    { d: "M12.5 14L14.4 14Q14.75 14 14.5 14.25L12.75 16Q12.5 16.25 12.85 16.25L14.75 16.25", accent: true, shape: "cut" },
    { d: "M16.5 15L17.9 15Q18.25 15 18 15.25L16.75 16.5Q16.5 16.75 16.85 16.75L18.25 16.75", accent: true, shape: "cut" },
  ],
});
