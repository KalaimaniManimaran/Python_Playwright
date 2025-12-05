# --------------------------------------------------------
# Test: Create Booking (Post request with static body)
# Request Type : POST
# Data : Hard coded data inside the test
# ----------------------------------------------------------
import json

from playwright.sync_api import Playwright

def test_create_booking(playwright: Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    #load the data from external json file
    file = open("testdatas/post_request_body.json","r")
    request_body = json.load(file)

    request_context = playwright.request.new_context()
    response = request_context.post(f"{base_url}/booking",data=request_body)

    #Pytest validations
    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print(response_body)

    assert "bookingid" in response_body
    assert "booking" in response_body

    # #data validations

    booking = response_body["booking"]
    assert booking["firstname"] == "Jim"
    assert booking["lastname"] == "Brown"
    assert booking["totalprice"] == 111

    #nested json data validation
    assert booking["bookingdates"]["checkin"] == "2018-01-01"
    assert booking["bookingdates"]["checkout"] == "2019-01-01"

    #Close the API Context
    request_context.dispose()
