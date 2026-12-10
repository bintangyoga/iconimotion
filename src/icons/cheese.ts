import { createIcon } from "../core/createIcon";

export const CheeseIcon = /* @__PURE__ */ createIcon({
  name: "cheese",
  category: "food",
  accent: "pop",
  nodes: [
    { d: "M9.25 9L13.97 6.12Q15 5.5 15.74 6.44L19.76 11.56Q20.5 12.5 20.5 13.7L20.5 17.8Q20.5 19 19.3 19L4.7 19Q3.5 19 3.5 17.8L3.5 13.7Q3.5 12.5 4.53 11.88Z", shape: "solid" },
    { d: "M3.5 12.5L20.5 12.5", shape: "cut" },
    { d: "M9 14.5a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", shape: "hole" },
    { d: "M15.75 14.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "hole" },
    { d: "M14.5 8.85a0.9 0.9 0 1 1 0 1.8a0.9 0.9 0 1 1 0 -1.8", shape: "hole" },
  ],
});
