// Opens a private story page: the key after the # of its link decrypts a whole HTML document (AES-GCM), which replaces this one.
(async () => {
  const note = document.getElementById("private-note");
  const bytes = (b64url) => {
    const b64 = b64url.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (b64url.length % 4)) % 4);
    return Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
  };
  try {
    const box = JSON.parse(document.getElementById("private-sealed").textContent);
    const key = await crypto.subtle.importKey("raw", bytes(window.location.hash.slice(1)), "AES-GCM", false, ["decrypt"]);
    const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv: bytes(box.iv) }, key, bytes(box.ct));
    document.open();
    document.write(new TextDecoder().decode(plain));
    document.close();
  } catch (err) {
    console.error("The sealed page did not open:", err);
    note.hidden = false;
  }
})();
