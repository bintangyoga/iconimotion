import { createIcon } from "../core/createIcon";

export const SquareTerminalIcon = /* @__PURE__ */ createIcon({
  name: "square-terminal",
  category: "developer",
  accent: "redraw",
  nodes: [
    { d: "M6 3.5H18a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7.5 9L9.44 10.94Q10.5 12 9.44 13.06L7.5 15", shape: "cut" },
    { d: "M12.5 15.5L16.5 15.5", accent: true, shape: "cut" },
  ],
});
