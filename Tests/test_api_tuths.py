"""
Basic Authentication
url:http://the-internet.herokuapp.com/basic_auth
username:admin
password: admin
"""



import base64
from playwright.sync_api import Playwright
def test_basic_auth(playwright:Playwright):
    request_content= playwright.request.new_context()
    credentials = base64.b64encode(b"admin:admin").decode("utf-8")
    response = request_content.get("http://the-internet.herokuapp.com/basic_auth",
                        headers={"Authorization":f"Basic {credentials}"})

    assert response.ok
    assert response.status == 200

    responseBody= response.text()
    print(responseBody)

    request_content.dispose()


