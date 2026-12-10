import { createIcon } from "../core/createIcon";

export const FirewallIcon = /* @__PURE__ */ createIcon({
  name: "firewall",
  category: "security",
  accent: "wiggle",
  nodes: [
    { d: "M5 12.5H19a2 2 0 0 1 2 2V19a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V14.5a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M3 16.75L21 16.75", shape: "cut" },
    { d: "M9 12.5L9 16.75", shape: "cut" },
    { d: "M15 12.5L15 16.75", shape: "cut" },
    { d: "M12 16.75L12 21", shape: "cut" },
    { d: "M12 11.06C10.24 11.06 9.14 9.83 9.14 8.2C9.14 6.88 10.02 6 10.55 5.34C10.68 6 10.99 6.44 11.56 6.66C11.56 5.12 12.22 3.8 13.54 3.14C13.76 4.46 15.52 5.56 15.52 8.2C15.52 9.83 14.42 11.06 12.66 11.06Z", accent: true, fillable: true, shape: "solid" },
  ],
});
