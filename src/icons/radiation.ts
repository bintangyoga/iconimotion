import { createIcon } from "../core/createIcon";

export const RadiationIcon = /* @__PURE__ */ createIcon({
  name: "radiation",
  category: "status",
  accent: "spin",
  nodes: [
    { d: "M12 10.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", filled: true, shape: "solid" },
    { d: "M9.4 7.5L7 3.4A9.5 9.5 0 0 0 2.5 11.3L7.2 11.3A4.8 4.8 0 0 1 9.4 7.5Z", accent: true, shape: "solid" },
    { d: "M17.2 12L21.95 11.97A9.5 9.5 120 0 0 17.36 4.12L15.01 8.19A4.8 4.8 120 0 1 17.2 12Z", accent: true, shape: "solid" },
    { d: "M9.4 16.5L7.05 20.63A9.5 9.5 240 0 0 16.14 20.58L13.79 16.51A4.8 4.8 240 0 1 9.4 16.5Z", accent: true, shape: "solid" },
  ],
});
