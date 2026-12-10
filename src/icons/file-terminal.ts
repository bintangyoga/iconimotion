import { createIcon } from "../core/createIcon";

export const FileTerminalIcon = /* @__PURE__ */ createIcon({
  name: "file-terminal",
  category: "files",
  accent: "nudge-right",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M9 12L10.44 13.44Q11.5 14.5 10.44 15.56L9 17", accent: true, shape: "cut" },
    { d: "M12.75 17L15.5 17", shape: "cut" },
  ],
});
