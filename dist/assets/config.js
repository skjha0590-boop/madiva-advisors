/* Site settings. Edit here, no rebuild needed. */
window.SITE_CONFIG = {
  // Free contact-form service: get a free access key at https://web3forms.com (enter the firm's email, key is mailed).
  // Leave empty to use the WhatsApp fallback (the enquiry opens in WhatsApp, prefilled).
  WEB3FORMS_KEY: "",
  WHATSAPP: "919051234504",
  // Public business email for the Contact by Email button.
  EMAIL: "info@madiva.in",
  // Source-copy deterrent (assets/protect.js). Set enabled:false to switch ALL of it off at once.
  // It only discourages casual copying. It does not hide source code and is not a security control.
  PROTECT: {
    enabled: true,      // master switch
    contextMenu: true,  // right-click menu on page content (not on links, forms or inputs)
    copy: true,         // text selection/copy on page content (inputs and links excluded)
    imageDrag: true,    // dragging images out of the page
    shortcuts: true     // Ctrl/Cmd+U, Ctrl/Cmd+Shift+I/J/C and F12 (not inside form fields)
  }
};
