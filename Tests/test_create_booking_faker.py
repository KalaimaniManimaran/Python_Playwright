# --------------------------------------------------------
# Test: Create Booking (Post request with static body)
# Request Type : POST
# Data : faker data
# ----------------------------------------------------------
from datetime import datetime, timedelta

from faker import Faker
from playwright.sync_api import Playwright

def test_create_booking(playwright: Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    faker = Faker()
    firstname = faker.first_name()
    lastname = faker.last_name()
    total_price = faker.random_int(min=100, max=5000)
    deposit_paid = faker.boolean()
    checkin_date = datetime.now().strftime("%Y-%m-%d")
    checkout_date = (datetime.now()+timedelta(days=5)).strftime("%Y-%m-%d")
    additional_needs = faker.word()

    request_body = {
                    "firstname":  firstname,
                    "lastname": lastname,
                    "totalprice": total_price,
                    "depositpaid": deposit_paid,
                    "bookingdates":
                          {
                            "checkin": checkin_date,
                            "checkout": checkout_date
                          },
                    "additionalneeds": additional_needs
                   }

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
    assert booking["firstname"] == firstname
    assert booking["lastname"] == lastname
    assert booking["totalprice"] ==  total_price

    #nested json data validation
    assert booking["bookingdates"]["checkin"] == checkin_date
    assert booking["bookingdates"]["checkout"] == checkout_date

    #Close the API Context
    request_context.dispose()
