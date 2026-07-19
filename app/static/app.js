const reminderForm = document.getElementById("reminder-form");
const reminderList = document.getElementById("reminder-list");
const reminderCount = document.getElementById("reminder-count");
const formMessage = document.getElementById("form-message");
const refreshButton = document.getElementById("refresh-button");

async function loadReminders() {
    reminderList.innerHTML =
        '<p class="empty-message">Loading reminders...</p>';

    try {
        const response = await fetch("/reminders");

        if (!response.ok) {
            throw new Error("Could not load reminders.");
        }

        const reminders = await response.json();

        reminderCount.textContent = reminders.length;
        displayReminders(reminders);
    } catch (error) {
        reminderList.innerHTML =
            `<p class="empty-message">${error.message}</p>`;
    }
}

function displayReminders(reminders) {
    if (reminders.length === 0) {
        reminderList.innerHTML =
            '<p class="empty-message">You have no reminders yet.</p>';

        return;
    }

    reminderList.innerHTML = reminders
        .map((reminder) => {
            const statusClass = reminder.completed
                ? "completed"
                : "pending";

            const statusText = reminder.completed
                ? "Completed"
                : "Pending";

            const dueDate = reminder.due_date
                ? formatDate(reminder.due_date)
                : "No due date";
            
            return `
                <article class="reminder-card">
                    <span class="reminder-id">#${reminder.id}</span>

                    <h3>${escapeHtml(reminder.title)}</h3>

                    <p>
                        ${
                            reminder.description
                                ? escapeHtml(reminder.description)
                                : "No description provided."
                        }
                    </p>

                    <div class="reminder-meta">
                        <span class="badge ${statusClass}">
                            ${statusText}
                        </span>

                        <span class="badge">
                            ${dueDate}
                        </span>
                        <span class="badge">
                            <button
                                class="delete-button"
                                type="button"
                                data-id="${reminder.id}"
                            >
                                Delete
                            </button>
                        </span>
                    </div>
                </article>
            `;
        })
        .join("");
}

reminderForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    formMessage.textContent = "Creating reminder...";
    formMessage.className = "form-message";

    const title = document.getElementById("title").value.trim();
    const description = document
        .getElementById("description")
        .value.trim();

    const dueDate = document.getElementById("due-date").value;

    const reminderData = {
        title: title,
        description: description || null,
        completed: false,
        due_date: dueDate || null
    };

    try {
        const response = await fetch("/reminders", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(reminderData)
        });

        if (!response.ok) {
            const errorData = await response.json();

            throw new Error(
                errorData.detail || "Could not create reminder."
            );
        }

        reminderForm.reset();

        formMessage.textContent = "Reminder created successfully.";
        formMessage.className = "form-message success";

        await loadReminders();
    } catch (error) {
        formMessage.textContent = error.message;
        formMessage.className = "form-message error";
    }
});

refreshButton.addEventListener("click", loadReminders);

reminderList.addEventListener("click", async (event) => {
    const deleteButton = event.target.closest(".delete-button");

    if (!deleteButton) {
        return;
    }

    const reminderId = deleteButton.dataset.id;

    if (!reminderId) {
        return;
    }

    const confirmed = window.confirm("Delete this reminder?");

    if (!confirmed) {
        return;
    }

    try {
        const response = await fetch(`/reminderD?Id=${reminderId}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            const errorData = await response.json();

            throw new Error(errorData.detail || "Could not delete reminder.");
        }

        formMessage.textContent = "Reminder deleted successfully.";
        formMessage.className = "form-message success";

        await loadReminders();
    } catch (error) {
        formMessage.textContent = error.message;
        formMessage.className = "form-message error";
    }
});

function formatDate(dateString) {
    const date = new Date(`${dateString}T00:00:00`);

    return date.toLocaleDateString(undefined, {
        year: "numeric",
        month: "short",
        day: "numeric"
    });
}

function escapeHtml(value) {
    const element = document.createElement("div");
    element.textContent = value;

    return element.innerHTML;
}

loadReminders();