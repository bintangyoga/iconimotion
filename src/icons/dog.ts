import { createIcon } from "../core/createIcon";

export const DogIcon = /* @__PURE__ */ createIcon({
  name: "dog",
  category: "nature",
  accent: "wiggle",
  nodes: [
    { d: "M12 4.5H12a5 5 0 0 1 5 5V15a5 5 0 0 1 -5 5H12a5 5 0 0 1 -5 -5V9.5a5 5 0 0 1 5 -5Z", shape: "solid" },
    { d: "M10 10.5h.01", shape: "cut" },
    { d: "M14 10.5h.01", shape: "cut" },
    { d: "M12 13.5a1.75 1.25 0 1 1 0 2.5a1.75 1.25 0 1 1 0 -2.5", shape: "cut" },
    { d: "M8.5 5.2C5.6 4.4 3.6 5.8 3.5 8.6c0 2.2.5 4.3 1.4 6 .5.9 1.6.9 2-.1L8 12", accent: true },
    { d: "M15.5 5.2C18.4 4.4 20.4 5.8 20.5 8.6C20.5 10.8 20 12.9 19.1 14.6C18.6 15.5 17.5 15.5 17.1 14.5L16 12", accent: true },
  ],
});
