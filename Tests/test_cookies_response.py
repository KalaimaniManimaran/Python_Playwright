from playwright.sync_api import Playwright


def test_cookies_response(playwright:Playwright):
    request_context=playwright.request.new_context()
    request_context.get("https://www.google.com/")

    cookies = request_context.storage_state()["cookies"]

    for cookie in cookies:
        print(f"name ==> {cookie['name']} Value ==> {cookie["value"]} secure ===> {cookie["secure"]}")


    # Check if AEC cookie is exist
    aec_cookie = None
    for cookie in cookies:
        if cookie["name"] == "AEC":
            aec_cookie = cookie
            break

    print(f"aec_cookie ==> {aec_cookie}")

    assert aec_cookie is not None





