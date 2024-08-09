def test_methodology_id_not_valid(client):
    response = client.get("api/v1/methodologies", query_string=dict(methodology_id=9999))
    assert response.status_code == 400, " for input parameters has changed."


def test_detection_results(client):
    assert client.get("api/v1/methodologies").status_code == 200

