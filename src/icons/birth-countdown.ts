import { createIcon } from "../core/createIcon";

export const BirthCountdownIcon = /* @__PURE__ */ createIcon({
  name: "birth-countdown",
  category: "pregnancy",
  accent: "flip",
  pivot: [12, 12],
  nodes: [
    { d: "M5.5 3.5L18.5 3.5" },
    { d: "M5.5 20.5L18.5 20.5" },
    { d: "M7.5 3.5v2.2a4.5 4.5 0 0 0 1.9 3.7L12 12l2.6-2.6a4.5 4.5 0 0 0 1.9-3.7V3.5", shape: "solid" },
    { d: "M7.5 20.5L7.5 18.3A4.5 4.5 0 0 1 9.4 14.6L12 12L14.6 14.6A4.5 4.5 0 0 1 16.5 18.3L16.5 20.5", shape: "solid" },
    { d: "M12 19.35C10.4 18.43 9.62 17.5 9.62 16.52C9.62 15.85 10.15 15.29 10.85 15.29C11.33 15.29 11.75 15.54 12 15.96C12.25 15.54 12.67 15.29 13.15 15.29C13.85 15.29 14.38 15.85 14.38 16.52C14.38 17.5 13.6 18.43 12 19.35Z", shape: "cut" },
  ],
});
