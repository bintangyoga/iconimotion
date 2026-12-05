import { injectStyles } from "iconimotion";
import { createRoot, hydrateRoot } from "react-dom/client";
import { App } from "./App";
import "./styles.css";

declare global {
  interface Window {
    __IM_PREVIEW__?: boolean;
  }
}

// The prerendered page already carries the icon stylesheet; this only adds it in dev and previews.
injectStyles();

const root = document.getElementById("root");
const path = window.__IM_PREVIEW__ ? "/" : location.pathname;
if (root) {
  if (root.firstElementChild) hydrateRoot(root, <App path={path} />);
  else createRoot(root).render(<App path={path} />);
}
