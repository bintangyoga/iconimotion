import { createIcon } from "../core/createIcon";

export const TestDigitalIcon = /* @__PURE__ */ createIcon({
  name: "test-digital",
  category: "pregnancy",
  accent: "pop",
  amplitude: 2.6,
  nodes: [
    { d: "M10 2.5H14a3.5 3.5 0 0 1 3.5 3.5V18a3.5 3.5 0 0 1 -3.5 3.5H10a3.5 3.5 0 0 1 -3.5 -3.5V6a3.5 3.5 0 0 1 3.5 -3.5Z", shape: "solid" },
    { d: "M10.25 5.5H13.75a1.5 1.5 0 0 1 1.5 1.5V12a1.5 1.5 0 0 1 -1.5 1.5H10.25a1.5 1.5 0 0 1 -1.5 -1.5V7a1.5 1.5 0 0 1 1.5 -1.5Z", shape: "cut" },
    { d: "M8.75 17.5L15.25 17.5", shape: "cut" },
    { d: "M12 7.75L12 11.25", accent: true, shape: "cut" },
    { d: "M10.25 9.5L13.75 9.5", accent: true, shape: "cut" },
  ],
});
