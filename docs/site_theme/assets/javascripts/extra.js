// 截图点击放大：文档里的配置台截图在正文宽度下会缩小，点击可看原图。
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll(".md-typeset img").forEach(function (img) {
    img.addEventListener("click", function () {
      var overlay = document.createElement("div");
      overlay.className = "hr-lightbox";
      overlay.setAttribute("role", "dialog");
      overlay.setAttribute("aria-label", "查看大图");
      var big = document.createElement("img");
      big.src = img.currentSrc || img.src;
      big.alt = img.alt || "";
      overlay.appendChild(big);
      overlay.addEventListener("click", function () {
        overlay.remove();
      });
      document.body.appendChild(overlay);
    });
  });
});

// 首页搜索按钮：优先聚焦顶栏搜索框；移动端则先打开搜索层。
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("[data-hr-search]").forEach(function (button) {
    button.addEventListener("click", function (event) {
      event.preventDefault();
      var input = document.querySelector(".md-search__input");
      if (!input) {
        var toggle = document.querySelector('label[for="__search"]');
        if (toggle) toggle.click();
        input = document.querySelector(".md-search__input");
      }
      if (input) {
        input.focus();
        input.select();
      }
    });
  });
});
