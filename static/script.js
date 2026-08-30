const sosButton = document.getElementById("sosButton");

if (sosButton) {
    sosButton.addEventListener("click", function () {

        if (!navigator.geolocation) {
            alert("Location is not supported by this browser.");
            return;
        }

        sosButton.disabled = true;
        sosButton.innerText = "Getting location...";

        navigator.geolocation.getCurrentPosition(
            function (position) {

                const latitude = position.coords.latitude;
                const longitude = position.coords.longitude;

                fetch("/sos", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        latitude: latitude,
                        longitude: longitude
                    })
                })
                .then(response => response.json())
                .then(data => {

                    if (data.success) {
                        alert("🚨 Emergency request created successfully!");
                        sosButton.innerText = "🚨 SOS SENT";
                    } else {
                        alert(data.message);
                        sosButton.disabled = false;
                        sosButton.innerText = "🚨 SOS";
                    }

                })
                .catch(error => {

                    console.error(error);

                    alert("Something went wrong. Please try again.");

                    sosButton.disabled = false;
                    sosButton.innerText = "🚨 SOS";
                });
            },

            function () {

                alert(
                    "Location permission is required to send an emergency request."
                );

                sosButton.disabled = false;
                sosButton.innerText = "🚨 SOS";
            }
        );
    });
}