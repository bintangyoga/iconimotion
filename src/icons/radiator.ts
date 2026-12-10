import { createIcon } from "../core/createIcon";

export const RadiatorIcon = /* @__PURE__ */ createIcon({
  name: "radiator",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M5.5 9.5H18.5a2 2 0 0 1 2 2V17.5a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V11.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7.75 9.5L7.75 19.5", shape: "cut" },
    { d: "M12 9.5L12 19.5", shape: "cut" },
    { d: "M16.25 9.5L16.25 19.5", shape: "cut" },
    { d: "M5.5 19.5L5.5 21" },
    { d: "M18.5 19.5L18.5 21" },
    { d: "M8.5 7c-.8-1 .8-2 0-3", accent: true },
    { d: "M12.5 7c-.8-1 .8-2 0-3", accent: true },
    { d: "M16.5 7c-.8-1 .8-2 0-3", accent: true },
  ],
});
