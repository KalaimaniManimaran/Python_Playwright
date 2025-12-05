from playwright.sync_api import Playwright


def test_header_response(playwright:Playwright):
    new_context = playwright.request.new_context()
    response = new_context.get("http://www.google.com/")
    assert response.status_text == "OK"
    assert response.status == 200
    headers = response.headers

    for key, value in headers.items():
        print(f"{key}----> {value}")

    # Validate specific headers values
    assert "text/html" in response.headers["content-type"]
    assert "gzip" in response.headers["content-encoding"]

    #Validate specific headers presence

    assert "set-cookie" in headers
    assert "accept-ranges" in headers


