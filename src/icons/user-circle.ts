import { createIcon } from "../core/createIcon";

export const UserCircleIcon = /* @__PURE__ */ createIcon({
  name: "user-circle",
  category: "people",
  accent: "lift",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M6.12 18.81A6 6 0 0 1 17.88 18.81", shape: "cut" },
    { d: "M12 6.75a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", accent: true, shape: "cut" },
  ],
});
