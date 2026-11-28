// Tiện ích nhỏ: reload iframe xem trước sau khi HTMX báo thay đổi, nút sao chép.
document.body.addEventListener("reloadPreview", function () {
  document.querySelectorAll("iframe[data-preview]").forEach(function (frame) {
    frame.contentWindow.location.reload();
  });
});

document.addEventListener("click", function (event) {
  var btn = event.target.closest("[data-copy]");
  if (!btn) return;
  var target = document.querySelector(btn.getAttribute("data-copy"));
  if (target && navigator.clipboard) {
    navigator.clipboard.writeText(target.innerText);
    var old = btn.textContent;
    btn.textContent = "Đã sao chép";
    setTimeout(function () { btn.textContent = old; }, 1400);
  }
});
