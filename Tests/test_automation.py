from playwright.sync_api import Playwright


def test_automation(playwright: Playwright):
    request_context=playwright.request.new_context()
    response = request_context.post("https://automationexercise.com")
    response_body = response.text()
    print(response_body)
