import { createIcon } from "../core/createIcon";

export const SafetyVestIcon = /* @__PURE__ */ createIcon({
  name: "safety-vest",
  category: "construction",
  accent: "lift",
  nodes: [
    { d: "M10.25 6.25L11.36 7.99Q12 9 12.64 7.99L14.86 4.51Q15.5 3.5 16.57 4.04L17.43 4.46Q18.5 5 18.37 6.19L18.13 8.31Q18 9.5 18.85 10.35L19.15 10.65Q20 11.5 20 12.7L20 19.3Q20 20.5 18.8 20.5L5.2 20.5Q4 20.5 4 19.3L4 12.7Q4 11.5 4.85 10.65L5.15 10.35Q6 9.5 5.87 8.31L5.63 6.19Q5.5 5 6.57 4.46L7.43 4.04Q8.5 3.5 9.14 4.51Z", shape: "solid" },
    { d: "M12 9L12 20.5", shape: "cut" },
    { d: "M4 15.5L20 15.5", accent: true, shape: "cut" },
  ],
});
