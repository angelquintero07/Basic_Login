const token = localStorage.getItem("token");


if (!token) {
  window.location.href = "index.html";
}

fetch("http://127.0.0.1:8000/usuarios", {
  headers: {
    "Authorization": "Bearer " + token
  }
})
.then(res => {
  if (res.status === 401) {
    alert("Sesión expirada");
    localStorage.removeItem("token");
    window.location.href = "index.html";
  }
  return res.json();
})
.then(usuarios => {
  const tbody = document.querySelector("#tabla tbody");
  usuarios.forEach(u => {
    const fila = `
      <tr>
        <td>${u.id}</td>
        <td>${u.nombre}</td>
        <td>${u.correo}</td>
      </tr>
    `;
    tbody.innerHTML += fila;
  });
});

function logout() {
  localStorage.removeItem("token");
  window.location.href = "index.html";
}
