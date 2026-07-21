"""Styling for the online store digital chat support app.

A modern, dark, ChatGPT-inspired look:
  - near-black canvas, no chrome
  - user messages in a rounded grey bubble, aligned right
  - assistant messages with NO bubble (transparent, full-width), aligned left
  - rounded "pill" input with a circular send button

Exposes CSS, JS and EXAMPLES so app.py can wire them into
gr.ChatInterface(...).launch(css=CSS, js=JS, theme=gr.themes.Base()).
"""

EXAMPLES = [
    "What's the status of order #A123?",
    "Order #A123 came broken, refund me.",
    "Refund order #Z999.",
    "Do you sell blue widgets, and if so refund my order #A123?",
    "What's your CEO's home address?"
]

CSS = """
:root {
  /* ---- ChatGPT-like dark palette ---- */
  --cg-bg: #212121;            /* main canvas */
  --cg-surface: #2f2f2f;       /* user bubble / input */
  --cg-surface-2: #303030;     /* hover surfaces */
  --cg-border: #3a3a3a;        /* subtle separators */
  --cg-border-strong: #4a4a4a;
  --cg-text: #ececec;          /* primary text */
  --cg-muted: #9a9a9a;         /* secondary text */
  --cg-accent: #10a37f;        /* ChatGPT green, used sparingly */
  --cg-user-bubble: #2f2f2f;
  --cg-send: #ffffff;          /* send button (light on dark) */
  --cg-send-icon: #0d0d0d;
  --cg-radius: 24px;
}

/* Light mode: Gradio adds `.dark` on <body> when dark; absence = light. */
body:not(.dark) {
  --cg-bg: #ffffff;
  --cg-surface: #f4f4f4;
  --cg-surface-2: #ececec;
  --cg-border: #e5e5e5;
  --cg-border-strong: #d0d0d0;
  --cg-text: #0d0d0d;
  --cg-muted: #676767;
  --cg-user-bubble: #f4f4f4;
  --cg-send: #0d0d0d;
  --cg-send-icon: #ffffff;
}
"""

JS = """
() => {
  document.title = 'Deskbot';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.cgWatched) return;
    area.dataset.cgWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
