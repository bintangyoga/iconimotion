import { createIcon } from "../core/createIcon";

export const StudentIcon = /* @__PURE__ */ createIcon({
  name: "student",
  category: "education",
  accent: "lift",
  nodes: [
    { d: "M12 8.25a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M6 21a6 6 0 0 1 12 0", shape: "solid" },
    { d: "M15.25 4.88L17.76 5.94Q18.5 6.25 17.76 6.56L12.74 8.69Q12 9 11.26 8.69L6.24 6.56Q5.5 6.25 6.24 5.94L11.26 3.81Q12 3.5 12.74 3.81Z", accent: true, shape: "solid" },
    { d: "M18.5 6.25L18.5 10", accent: true },
  ],
});
