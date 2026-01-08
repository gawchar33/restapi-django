const API_URL = "http://127.0.0.1:8000/api/users/";

function loadUsers() {
    fetch(API_URL)
        .then(res => res.json())
        .then(data => {
            const body = document.getElementById("usersTableBody");
            body.innerHTML = "";

            data.forEach(user => {
                const row = `
                    <tr>
                        <td>${user.id}</td>
                        <td>${user.username}</td>
                        <td>${user.email}</td>
                        <td>${user.first_name || ''}</td>
                        <td>${user.last_name || ''}</td>
                        <td>${user.is_active ? 'Yes' : 'No'}</td>
                        <td>
                            <button class="btn btn-sm btn-danger">Delete</button>
                        </td>
                    </tr>
                `;
                body.innerHTML += row;
            });
        });
}

function addUser() {
    fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            username: document.getElementById("username").value,
            email: document.getElementById("email").value,
            first_name: document.getElementById("first_name").value,
            last_name: document.getElementById("last_name").value
        })
    })
    .then(() => {
        loadUsers();
    });
}

loadUsers(); // auto load on page open
