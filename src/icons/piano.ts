import { createIcon } from "../core/createIcon";

export const PianoIcon = /* @__PURE__ */ createIcon({
  name: "piano",
  category: "music",
  accent: "nudge-down",
  nodes: [
    { d: "M5.5 4.5H18.5a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V7a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M6.3 4.5L6.3 10.9Q6.3 11.5 6.9 11.5L8.1 11.5Q8.7 11.5 8.7 10.9L8.7 4.5", shape: "cut" },
    { d: "M15.3 4.5L15.3 10.9Q15.3 11.5 15.9 11.5L17.1 11.5Q17.7 11.5 17.7 10.9L17.7 4.5", shape: "cut" },
    { d: "M7.5 11.5L7.5 19.5", shape: "cut" },
    { d: "M12 11.5L12 19.5", shape: "cut" },
    { d: "M16.5 11.5L16.5 19.5", shape: "cut" },
    { d: "M10.8 4.5L10.8 10.9Q10.8 11.5 11.4 11.5L12.6 11.5Q13.2 11.5 13.2 10.9L13.2 4.5", accent: true, shape: "cut" },
  ],
});
