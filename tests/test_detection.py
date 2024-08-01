def test_detection_results_required_params_failure(client):
    response = client.get("api/v1/results")
    assert response.status_code == 400, "DetectionResultsSchema for input parameters has changed."


def test_detection_results(client):
    assert client.get("api/v1/results", query_string=dict(detection_id=1940,
                                                          start_time="2024-06-18 13:00:00",
                                                          end_time="2024-06-18 23:55:00",
                                                          detection_group="Salina",
                                                          per_page=2)).status_code == 200

