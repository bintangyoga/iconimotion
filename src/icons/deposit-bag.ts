import { createIcon } from "../core/createIcon";

export const DepositBagIcon = /* @__PURE__ */ createIcon({
  name: "deposit-bag",
  category: "commerce",
  accent: "wiggle",
  pivot: [17, 7.5],
  amplitude: 3,
  nodes: [
    { d: "M12 3.25L16.6 3.25Q19.1 3.25 19.37 5.74L20.73 18.26Q21 20.75 18.5 20.75L5.5 20.75Q3 20.75 3.27 18.26L4.63 5.74Q4.9 3.25 7.4 3.25Z", shape: "solid" },
    { d: "M4.5 7.5L19.5 7.5", shape: "cut" },
    { d: "M17 7.5L17 10.75", accent: true, shape: "cut" },
    { d: "M14.75 13C14.25 12.2 13.25 11.9 12 11.9C10.4 11.9 9.25 12.5 9.25 13.5C9.25 15.75 14.75 14.5 14.75 16.75C14.75 17.75 13.6 18.35 12 18.35C10.75 18.35 9.75 18.1 9.25 17.3", shape: "cut" },
    { d: "M12 10.9V11.9M12 18.35V18.6", shape: "cut" },
  ],
});
