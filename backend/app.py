
from pathlib import Path

from flask import Flask, jsonify, request, render_template

from backend.services.ai_service import summarize_text

from backend.database import (
    create_table,
    create_feedback_table,
    insert_note,
    get_all_notes,
    get_note_by_id,
    delete_note,
    update_note,
    insert_feedback
)

BASE_DIR = Path(__file__).resolve().parent.parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "frontend" / "templates"),
    static_folder=str(BASE_DIR / "frontend" / "static")
)

create_table()
create_feedback_table()

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# GET: Retrieve all notes
@app.route("/api/notes", methods=["GET"])
def get_notes():
    notes = get_all_notes()
    return jsonify(notes)


# GET: Retrieve one note by ID
@app.route("/api/notes/<int:note_id>", methods=["GET"])
def get_note(note_id):
    note = get_note_by_id(note_id)

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    return jsonify(note)


# POST: Create a note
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


# PUT: Update a note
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


# DELETE: Delete a note
@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def remove_note(note_id):
    deleted = delete_note(note_id)

    if not deleted:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Note deleted successfully!"})


@app.route("/api/notes/<int:note_id>/summarize", methods=["POST"])
def summarize_note(note_id):
    note = get_note_by_id(note_id)

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    content = note["content"].strip()

    if not content:
        return jsonify({"error": "Note content is empty"}), 400

    summary = summarize_text(content)

    return jsonify({
        "note_id": note_id,
        "summary": summary
    })

@app.route("/api/notes/<int:note_id>/feedback", methods=["POST"])
def save_feedback(note_id):
    note = get_note_by_id(note_id)

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    data = request.get_json()

    if not data or data.get("feedback") not in ["positive", "negative"]:
        return jsonify({"error": "Invalid feedback"}), 400

    insert_feedback(note_id, data["feedback"])

    return jsonify({
        "message": "Feedback saved successfully",
        "note_id": note_id,
        "feedback": data["feedback"]
    }), 201

if __name__ == "__main__":
    app.run(debug=True)
