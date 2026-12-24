import { createIcon } from "../core/createIcon";

export const PinwheelIcon = /* @__PURE__ */ createIcon({
  name: "pinwheel",
  category: "baby",
  accent: "spin",
  pivot: [12, 9.5],
  nodes: [
    { d: "M12 12L12 21" },
    { d: "M12 9.5L12 3.5C14.6 3.8 16.2 5.3 16.5 7.3Z", accent: true, shape: "solid" },
    { d: "M12 9.5L18 9.5C17.7 12.1 16.2 13.7 14.2 14Z", accent: true, shape: "solid" },
    { d: "M12 9.5L12 15.5C9.4 15.2 7.8 13.7 7.5 11.7Z", accent: true, shape: "solid" },
    { d: "M12 9.5L6 9.5C6.3 6.9 7.8 5.3 9.8 5Z", accent: true, shape: "solid" },
  ],
});
