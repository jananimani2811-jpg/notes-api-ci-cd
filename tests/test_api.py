from app import app

app.testing = True
client = app.test_client()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_get_notes():
    response = client.get("/notes")
    assert response.status_code == 200


def test_add_note():
    response = client.post("/notes", json={"text": "Hello"})
    assert response.status_code == 201


def test_empty_note():
    response = client.post("/notes", json={"text": ""})
    assert response.status_code == 400


def test_delete_note():
    response = client.post("/notes", json={"text": "Delete me"})
    note_id = response.json["id"]

    response = client.delete("/notes/" + str(note_id))
    assert response.status_code == 200


def test_invalid_delete():
    response = client.delete("/notes/999")
    assert response.status_code == 404


def test_invalid_url():
    response = client.get("/wrong")
    assert response.status_code == 404
