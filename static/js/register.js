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
function sendOTP(){

    const button = event.target;
    button.disabled = true;

    const email = document.querySelector("input[name='email']").value;

    fetch("/send_email_otp", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "email=" + email
    })
    .then(res => res.text())
    .then(data => {
        alert("OTP sent to your email");
        document.getElementById("otpSection").classList.remove("hidden");
    });
}

// VERIFY OTP
function verifyOTP(){

    let entered = document.getElementById("otpInput").value;

    if(entered === generatedOTP){
        return true;
    }else{
        document.getElementById("msg").innerHTML =
            "❌ Incorrect OTP";
        document.getElementById("msg").style.color="red";
        return false;
    }
}