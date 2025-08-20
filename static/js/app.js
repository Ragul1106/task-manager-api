document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("taskForm");
  const input = document.getElementById("taskInput");
  const table = document.getElementById("taskTable");
  const alertContainer = document.getElementById("alert-container");

  function showAlert(message, type="success") {
    const alert = document.createElement("div");
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.role = "alert";
    alert.innerHTML = `
      ${message}
      <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    alertContainer.appendChild(alert);
    setTimeout(() => alert.remove(), 3000);
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const title = input.value.trim();
    if (!title) return;

    const response = await fetch("/api/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title })
    });

    if (response.ok) {
      const task = await response.json();
      const row = document.createElement("tr");
      row.setAttribute("data-id", task.id);
      row.innerHTML = `
        <td>${task.id}</td>
        <td>${task.title}</td>
        <td><button class="btn btn-danger btn-sm delete-btn">Delete</button></td>
      `;
      table.appendChild(row);
      input.value = "";
      showAlert("Task added successfully!");
    } else {
      showAlert("Error adding task", "danger");
    }
  });

  table.addEventListener("click", async (e) => {
    if (e.target.classList.contains("delete-btn")) {
      const row = e.target.closest("tr");
      const id = row.getAttribute("data-id");

      const response = await fetch(`/api/tasks/${id}`, { method: "DELETE" });
      if (response.ok) {
        row.remove();
        showAlert("Task deleted successfully!", "warning");
      } else {
        showAlert("Error deleting task", "danger");
      }
    }
  });
});
