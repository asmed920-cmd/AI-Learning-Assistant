const notes = [];

const form = document.querySelector("form");
const notesList = document.getElementById("notes-list");
const searchInput = document.getElementById("search");

function searchNotes() {
    const keyword = searchInput.value.toLowerCase();

    const filteredNotes = notes.filter(function(note) {
        return (
            note.title.toLowerCase().includes(keyword) ||
            note.content.toLowerCase().includes(keyword) ||
            note.category.toLowerCase().includes(keyword)
        );
    });

    displayNotes(filteredNotes);
}

function displayNotes(filteredNotes = notes) {
    notesList.innerHTML = "";

    filteredNotes.forEach(function(note) {
        const noteElement = document.createElement("div");

        const title = document.createElement("h3");
        title.textContent = note.title;

        const content = document.createElement("p");
        content.textContent = note.content;

        const category = document.createElement("small");
        category.textContent = note.category;

        noteElement.append(title, content, category);
        notesList.appendChild(noteElement);
    });
}

searchInput.addEventListener("input", searchNotes);

form.addEventListener("submit", function(event) {
    event.preventDefault();

    const title = document.getElementById("title").value;
    const content = document.getElementById("content").value;
    const category = document.getElementById("category").value;

    const note = {
        title: title,
        content: content,
        category: category
    };

    notes.push(note);

    searchNotes();

    form.reset();
});