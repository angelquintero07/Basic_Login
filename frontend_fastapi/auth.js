function login() {
  const correo = document.getElementById("correo").value;
  const password = document.getElementById("password").value;

  fetch("http://127.0.0.1:8000/login", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      correo: correo,
      password: password
    })
  })
  .then(res => res.json())
  .then(data => {
    console.log(data);

    if (data.access_token) {
      localStorage.setItem("token", data.access_token);
      alert("Login OK");
      window.location.href = "dashboard.html";
    } else {
      alert("Credenciales incorrectas");
    }
  })
  .catch(err => {
    console.error(err);
    alert("Error servidor");
  });
}
