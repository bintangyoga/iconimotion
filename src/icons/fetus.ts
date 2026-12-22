import { createIcon } from "../core/createIcon";

export const FetusIcon = /* @__PURE__ */ createIcon({
  name: "fetus",
  category: "pregnancy",
  accent: "wiggle",
  amplitude: 2.6,
  nodes: [
    { d: "M12.5 3.25A4.25 4.25 0 1 1 12.5 11.75A4.25 4.25 0 1 1 12.5 3.25", shape: "solid" },
    { d: "M15.5 10.5C17.75 12.75 18 17 15.25 19.5C12.75 21.75 8.5 21.5 6.5 19C4.75 16.75 5.75 13.75 8.25 13.25C9.5 13 10.75 13.75 11 15", shape: "solid" },
    { d: "M10.75 17.5L14.25 15.5", accent: true, shape: "cut" },
  ],
});
