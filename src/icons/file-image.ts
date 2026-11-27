import { createIcon } from "../core/createIcon";

export const FileImageIcon = /* @__PURE__ */ createIcon({
  name: "file-image",
  category: "files",
  accent: "lift",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M7.5 17.5L9.93 15.07Q10.5 14.5 11.14 14.98L11.86 15.52Q12.5 16 13.07 15.43L13.93 14.57Q14.5 14 15.07 14.57L16.5 16", shape: "cut" },
    { d: "M9.5 10.75a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "cut" },
  ],
});
