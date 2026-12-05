import { createIcon } from "../core/createIcon";

export const CertificateIcon = /* @__PURE__ */ createIcon({
  name: "certificate",
  category: "education",
  accent: "swing",
  nodes: [
    { d: "M5 4H19a2 2 0 0 1 2 2V14.5a2 2 0 0 1 -2 2H5a2 2 0 0 1 -2 -2V6a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7 8L17 8", shape: "cut" },
    { d: "M7 11L12 11", shape: "cut" },
    { d: "M16.5 12.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "inset" },
    { d: "M15 17.1 14 21l2.5-1.3L19 21l-1-3.9", accent: true },
  ],
});
