
const form = document.querySelector("form");
const notesList = document.getElementById("notes-list");
const searchInput = document.getElementById("search");

async function getNotes() {
    const response = await fetch("/api/notes");
    const notes = await response.json();

    displayNotes(notes);
}

function displayNotes(notes) {
    notesList.innerHTML = "";

    notes.forEach(function(note) {
        const noteElement = document.createElement("div");

        const title = document.createElement("h3");
        title.textContent = note.title;

        const content = document.createElement("p");
        content.textContent = note.content;

        const category = document.createElement("small");
        category.textContent = note.category;

// Create Delete button
const deleteButton = document.createElement("button");
deleteButton.textContent = "Delete";

deleteButton.addEventListener("click", async function() {
    const response = await fetch(`/api/notes/${note.id}`, {
        method: "DELETE"
    });

    if (response.ok) {
        getNotes();
    }
});

noteElement.append(title, content, category, deleteButton);
notesList.appendChild(noteElement);

    });
}

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const note = {
        title: document.getElementById("title").value,
        content: document.getElementById("content").value,
        category: document.getElementById("category").value
    };

    await fetch("/api/notes", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(note)
    });

    form.reset();

    getNotes();
});

searchInput.addEventListener("input", async function() {
    const response = await fetch("/api/notes");
    const notes = await response.json();

    const keyword = searchInput.value.toLowerCase();

    const filteredNotes = notes.filter(function(note) {
        return (
            note.title.toLowerCase().includes(keyword) ||
            note.content.toLowerCase().includes(keyword) ||
            note.category.toLowerCase().includes(keyword)
        );
    });

    displayNotes(filteredNotes);
});

getNotes();
