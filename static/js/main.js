document.addEventListener("DOMContentLoaded", function() {
    // Manejo de botones de verificación Verde Check / Rojo X
    const checkVerifyContainers = document.querySelectorAll(".check-verify-container");
    checkVerifyContainers.forEach(container => {
        const greenBtn = container.querySelector(".btn-green-check");
        const redBtn = container.querySelector(".btn-red-cross");
        const hiddenInput = container.querySelector(".hidden-check-input");
        const subInputContainer = container.closest(".field-group")?.querySelector(".sub-input-container");

        if (greenBtn && redBtn && hiddenInput) {
            greenBtn.addEventListener("click", function(e) {
                e.preventDefault();
                hiddenInput.value = "yes";
                greenBtn.classList.add("active");
                redBtn.classList.remove("active");
                if (subInputContainer) {
                    subInputContainer.style.display = "none";
                }
            });

            redBtn.addEventListener("click", function(e) {
                e.preventDefault();
                hiddenInput.value = "no";
                redBtn.classList.add("active");
                greenBtn.classList.remove("active");
                if (subInputContainer) {
                    subInputContainer.style.display = "block";
                }
            });
        }
    });

    // Subida de archivos en la pantalla de Digitalizar
    const selectFileBtn = document.getElementById("selectFileBtn");
    const fileInput = document.getElementById("formFileInput");
    const fileNameDisplay = document.getElementById("fileNameDisplay");

    if (selectFileBtn && fileInput) {
        selectFileBtn.addEventListener("click", function(e) {
            e.preventDefault();
            fileInput.click();
        });

        fileInput.addEventListener("change", function() {
            if (fileInput.files && fileInput.files[0]) {
                const name = fileInput.files[0].name;
                if (fileNameDisplay) {
                    fileNameDisplay.textContent = "Archivo subido: " + name;
                }
            }
        });
    }
});
