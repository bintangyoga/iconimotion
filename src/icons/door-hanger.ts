import { createIcon } from "../core/createIcon";

export const DoorHangerIcon = /* @__PURE__ */ createIcon({
  name: "door-hanger",
  category: "baby",
  accent: "swing",
  nodes: [
    { d: "M7 21.5V8a5 5 0 0 1 10 0v13.5Z", accent: true, shape: "solid" },
    { d: "M12 5.5a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "hole" },
    { d: "M13.6 9.3L17 11.5", accent: true, shape: "cut" },
    { d: "M12.99 17.2A2.24 2.24 0 1 1 10.05 14.26A1.82 1.82 0 0 0 12.99 17.2Z", accent: true, shape: "cut" },
    { d: "M13 13.75L14.4 13.75Q14.75 13.75 14.5 14L13.25 15.25Q13 15.5 13.35 15.5L14.75 15.5", accent: true, shape: "cut" },
  ],
});
