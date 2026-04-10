// Preview image before upload
document.getElementById("imageInput").addEventListener("change", function () {
    const file = this.files[0];
    const preview = document.getElementById("previewImage");

    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }
});


// Upload image to backend
function uploadImage() {
    const input = document.getElementById("imageInput");
    const file = input.files[0];

    if (!file) {
        alert("Please select an image first!");
        return;
    }

    const formData = new FormData();
    formData.append("image", file);

    fetch("/predict", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        console.log(data);

        // Show results
        document.getElementById("result").style.display = "block";
        document.getElementById("breed").innerText = data.breed;
        document.getElementById("confidence").innerText = data.confidence;
        document.getElementById("health").innerText = data.health_score;
        document.getElementById("disease").innerText = data.disease;
    })
    .catch(error => {
        console.error("Error:", error);
        alert("Something went wrong!");
    });
}