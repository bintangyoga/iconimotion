import { createIcon } from "../core/createIcon";

export const ToyRobotIcon = /* @__PURE__ */ createIcon({
  name: "toy-robot",
  category: "baby",
  accent: "wiggle",
  nodes: [
    { d: "M12 4.25L12 5.5" },
    { d: "M12 2.25a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", shape: "solid" },
    { d: "M8.5 5.5H15.5a2 2 0 0 1 2 2V10.5a2 2 0 0 1 -2 2H8.5a2 2 0 0 1 -2 -2V7.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M9.75 9h.01", shape: "cut" },
    { d: "M14.25 9h.01", shape: "cut" },
    { d: "M9.25 14H14.75a1.75 1.75 0 0 1 1.75 1.75V18.75a1.75 1.75 0 0 1 -1.75 1.75H9.25a1.75 1.75 0 0 1 -1.75 -1.75V15.75a1.75 1.75 0 0 1 1.75 -1.75Z", shape: "solid" },
    { d: "M12 16a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", shape: "cut" },
    { d: "M7.5 15.5L4.5 18", accent: true },
    { d: "M16.5 15.5L19.5 18", accent: true },
  ],
});
