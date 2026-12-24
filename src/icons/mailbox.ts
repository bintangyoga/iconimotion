import { createIcon } from "../core/createIcon";

export const MailboxIcon = /* @__PURE__ */ createIcon({
  name: "mailbox",
  category: "household",
  accent: "sway",
  pivot: [16.5, 11],
  nodes: [
    { d: "M3.5 17.5V11.5a4 4 0 0 1 8 0v6Z", shape: "solid" },
    { d: "M7.5 7.5h9a4 4 0 0 1 4 4v6h-9" },
    { d: "M12 17.5L12 21" },
    { d: "M16.5 11L16.5 4.1Q16.5 3.5 17.1 3.5L19.4 3.5Q20 3.5 20 4.1L20 5.4Q20 6 19.4 6L16.5 6", accent: true },
  ],
});
