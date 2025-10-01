document.addEventListener("DOMContentLoaded", function () {
    const flag = document.getElementById("success-flag");
    if (flag && flag.dataset.show === "true") {
        alert("🎉 Registration successful!");
    }
});