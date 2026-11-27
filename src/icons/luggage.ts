import { createIcon } from "../core/createIcon";

export const LuggageIcon = /* @__PURE__ */ createIcon({
  name: "luggage",
  category: "travel",
  accent: "lift",
  nodes: [
    { d: "M8.5 7H15.5a3 3 0 0 1 3 3V16.5a3 3 0 0 1 -3 3H8.5a3 3 0 0 1 -3 -3V10a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M9 7V4.5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1V7" },
    { d: "M9.5 10.5L9.5 16", shape: "cut" },
    { d: "M14.5 10.5L14.5 16", shape: "cut" },
    { d: "M8.5 21.25h.01" },
    { d: "M15.5 21.25h.01" },
  ],
});
