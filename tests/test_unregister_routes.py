def test_unregister_removes_student_from_activity(client):
    email = "michael@mergington.edu"

    before = client.get("/activities").json()["Chess Club"]["participants"]
    assert email in before

    response = client.post("/activities/Chess Club/unregister", params={"email": email})

    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from Chess Club"}

    after = client.get("/activities").json()["Chess Club"]["participants"]
    assert email not in after


def test_unregister_returns_404_for_unknown_activity(client):
    response = client.post(
        "/activities/Unknown Club/unregister", params={"email": "student@mergington.edu"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_returns_404_for_non_enrolled_student(client):
    response = client.post(
        "/activities/Chess Club/unregister", params={"email": "notenrolled@mergington.edu"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not found in this activity"
