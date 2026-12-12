import { createIcon } from "../core/createIcon";

export const JoggersIcon = /* @__PURE__ */ createIcon({
  name: "joggers",
  category: "clothing",
  accent: "swing",
  nodes: [
    { d: "M17.75 7.25L17.94 10.5Q18 11.5 17.87 12.49L16.88 20.01Q16.75 21 15.75 21L14.25 21Q13.25 21 13.13 20.01L12.12 11.49Q12 10.5 11.88 11.49L10.87 20.01Q10.75 21 9.75 21L8.25 21Q7.25 21 7.12 20.01L6.13 12.49Q6 11.5 6.06 10.5L6.44 4Q6.5 3 7.5 3L16.5 3Q17.5 3 17.56 4Z", shape: "solid" },
    { d: "M6.5 5.75L17.5 5.75", shape: "cut" },
    { d: "M11 5.75L10.5 8.5", accent: true, shape: "cut" },
    { d: "M13 5.75L13.5 8.5", accent: true, shape: "cut" },
    { d: "M7.3 18.75L10.6 18.75", shape: "cut" },
    { d: "M13.4 18.75L16.7 18.75", shape: "cut" },
  ],
});
