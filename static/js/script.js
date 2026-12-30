document.addEventListener("DOMContentLoaded", function () {

    console.log(
        "Century Cargo Movers website loaded successfully."
    );

    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function () {

            const button = form.querySelector(
                'button[type="submit"]'
            );

            if (button && form.checkValidity()) {

                button.disabled = true;

                button.textContent = "Submitting...";

            }

        });

    });

});