
const form = document.querySelector("form");
const notesList = document.getElementById("notes-list");
const searchInput = document.getElementById("search");

let editingNoteId = null;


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

        // EDIT BUTTON
        const editButton = document.createElement("button");
        editButton.textContent = "Edit";

        editButton.addEventListener("click", function() {
            document.getElementById("title").value = note.title;
            document.getElementById("content").value = note.content;
            document.getElementById("category").value = note.category;

            editingNoteId = note.id;
        });

        // DELETE BUTTON
        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";

        deleteButton.addEventListener("click", async function() {
            const response = await fetch(`/api/notes/${note.id}`, {
                method: "DELETE"
            });

            if (response.ok) {
                if (editingNoteId === note.id) {
                    form.reset();
                    editingNoteId = null;
                }

                getNotes();
            }
        });

        // SUMMARIZE BUTTON
        const summarizeButton = document.createElement("button");
        summarizeButton.textContent = "Summarize";

        summarizeButton.addEventListener("click", async function() {
            summarizeButton.textContent = "Generating...";
            summarizeButton.disabled = true;

            try {
                const response = await fetch(
                    `/api/notes/${note.id}/summarize`,
                    {
                        method: "POST"
                    }
                );

                const data = await response.json();

const summaryCard = document.createElement("div");
summaryCard.classList.add("summary-card");

const summaryTitle = document.createElement("h4");
summaryTitle.textContent = "AI Summary";

const summaryText = document.createElement("p");
summaryText.textContent = data.summary || data.error;

summaryCard.append(summaryTitle, summaryText);

noteElement.appendChild(summaryCard);

                if (!response.ok) {
                    throw new Error(data.error || "Summary failed");
                }

            } catch (error) {
                console.error(error);
                alert(error.message);
            } finally {
                summarizeButton.textContent = "Summarize";
                summarizeButton.disabled = false;
            }
        });

        // ADD EVERYTHING TO THE NOTE
        noteElement.append(
            title,
            content,
            category,
            editButton,
            deleteButton,
            summarizeButton
        );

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

    let response;

    if (editingNoteId === null) {

        // CREATE: POST
        response = await fetch("/api/notes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(note)
        });

    } else {

        // UPDATE: PUT
        response = await fetch(`/api/notes/${editingNoteId}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(note)
        });
    }

    if (response.ok) {
        form.reset();
        editingNoteId = null;
        getNotes();
    } else {
        alert("Something went wrong. Please try again.");
    }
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
