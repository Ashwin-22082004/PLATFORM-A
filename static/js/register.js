let generatedOTP = "";

// IMAGE PREVIEW
function previewPhoto(event){
    const file = event.target.files[0];
    const img = document.getElementById("preview");

    if(file){
        img.src = URL.createObjectURL(file);
    }
}

// SEND OTP
function sendOTP(event){

    if(event){
        event.preventDefault();
    }

    const email = document.querySelector("input[name='email']").value;

    if(!email){
        alert("Enter email first");
        return;
    }

    fetch("/send_email_otp", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "email=" + email
    })
    .then(res => res.text())
    .then(data => {
        alert(data);
        document.getElementById("otpSection").classList.remove("hidden");
    })
    .catch(err => {
        console.error("Error:", err);
    });
}