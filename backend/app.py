
from pathlib import Path

from flask import Flask, jsonify, request, render_template
from backend.database import create_table, insert_note, get_all_notes

from backend.database import (
    create_table,
    insert_note,
    get_all_notes,
    delete_note
)

BASE_DIR = Path(__file__).resolve().parent.parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "frontend" / "templates"),
    static_folder=str(BASE_DIR / "frontend" / "static")
)

create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/notes", methods=["GET"])
def get_notes():
    notes = get_all_notes()
    return jsonify(notes)


@app.route("/api/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    insert_note(
        data["title"],
        data["content"],
        data["category"]
    )

    return jsonify({
        "message": "Note saved successfully!"
    }), 201



@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def remove_note(note_id):
    deleted = delete_note(note_id)

    if not deleted:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note deleted successfully!"})


from backend.database import (
    create_table,
    insert_note,
    get_all_notes,
    delete_note,
    update_note
)

@app.route("/api/notes/<int:note_id>", methods=["PUT"])
def edit_note(note_id):
    data = request.get_json()

    updated = update_note(
        note_id,
        data["title"],
        data["content"],
        data["category"]
    )

    if not updated:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note updated successfully!"})


if __name__ == "__main__":
    app.run(debug=True)
