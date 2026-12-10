import { createIcon } from "../core/createIcon";

export const FlashcardsIcon = /* @__PURE__ */ createIcon({
  name: "flashcards",
  category: "education",
  accent: "flip-x",
  nodes: [
    { d: "M7.5 8.5V7a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-2" },
    { d: "M5.5 8.5H14.5a2 2 0 0 1 2 2V17.5a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V10.5a2 2 0 0 1 2 -2Z", accent: true, shape: "solid" },
    { d: "M6.5 12.25L13.5 12.25", accent: true, shape: "cut" },
    { d: "M6.5 15.75L11 15.75", accent: true, shape: "cut" },
  ],
});
