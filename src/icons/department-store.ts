import { createIcon } from "../core/createIcon";

export const DepartmentStoreIcon = /* @__PURE__ */ createIcon({
  name: "department-store",
  category: "commerce",
  accent: "sway",
  pivot: [12, 3.75],
  amplitude: 3,
  nodes: [
    { d: "M12 6L12 2.5" },
    { d: "M12 2.75L15.12 3.64Q15.5 3.75 15.12 3.86L12 4.75", accent: true },
    { d: "M6 6H18a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H6a2 2 0 0 1 -2 -2V8a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M8 9h.01", shape: "cut" },
    { d: "M12 9h.01", shape: "cut" },
    { d: "M16 9h.01", shape: "cut" },
    { d: "M8 12h.01", shape: "cut" },
    { d: "M12 12h.01", shape: "cut" },
    { d: "M16 12h.01", shape: "cut" },
    { d: "M4 14.75L20 14.75", shape: "cut" },
    { d: "M10 20.5L10 17.85Q10 17.25 10.6 17.25L13.4 17.25Q14 17.25 14 17.85L14 20.5", shape: "cut" },
  ],
});
