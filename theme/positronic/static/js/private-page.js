// Opens a private page: the key after the # of its link decrypts the sealed content (AES-GCM) in the browser.
(function () {
  const sealed = document.getElementById("private-sealed");
  const target = document.getElementById("private-content");
  const note = document.getElementById("private-note");
  const key = window.location.hash.slice(1);
  if (!sealed || !target || !key || !(window.crypto && window.crypto.subtle)) return;

  const bytes = (b64url) => {
    const b64 = b64url.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (b64url.length % 4)) % 4);
    return Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
  };

  (async () => {
    try {
      const box = JSON.parse(sealed.textContent);
      const cryptoKey = await crypto.subtle.importKey("raw", bytes(key), "AES-GCM", false, ["decrypt"]);
      const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv: bytes(box.iv) }, cryptoKey, bytes(box.ct));
      target.innerHTML = new TextDecoder().decode(plain);
      target.hidden = false;
      note.hidden = true;
    } catch (err) {
      note.textContent = "This link does not open the page. Please check that you copied all of it, with the part after the # sign.";
    }
  })();
})();
