"""
1. Create Booking (POST) ---> booking id
2. Get Booking Details (GET) - By ID, By Names, By Dates
3. Create Token (Post/auth)
4. Partial Update Booking (PATCH)
#5. Full Update Booking (Put)
"""
import json
import time

import pytest
from anyio import sleep
from playwright.sync_api import Playwright

base_url = "https://restful-booker.herokuapp.com"


def Json_file(file_path):
    data = open(file_path, "r")
    file = json.load(data)
    return file


@pytest.fixture
def requestContext(playwright: Playwright):
    context = playwright.request.new_context()
    yield context
    context.dispose()


def test_CreateBooking(requestContext):
    data = Json_file("testdatas/post_request_body.json")
    response = requestContext.post(f"{base_url}/booking", data=data)

    assert response.ok
    assert response.status == 200

    # data validations
    response_body = response.json()
    print(response_body)
    assert "bookingid" in response_body
    assert "booking" in response_body

    booking = response_body["booking"]
    assert booking["firstname"] == data["firstname"]
    assert booking["lastname"] == data["lastname"]
    assert booking["totalprice"] == data["totalprice"]

    # nested json data validation
    assert booking["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert booking["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]

    # We are making booking id is global to access in other  test methods
    global booking_id
    booking_id = response_body["bookingid"]
    global first_name
    first_name = booking["firstname"]
    global last_name
    last_name = booking["lastname"]
    global checkin_date
    checkin_date = booking["bookingdates"]["checkin"]
    global checkout_date
    checkout_date = booking["bookingdates"]["checkout"]


# 2. Get Booking Details (GET) - By ID, By Names, By Dates

def test_GetBooking_by_id(requestContext):
    response = requestContext.get(f"{base_url}/booking/{booking_id}")

    assert response.ok
    assert response.status == 200

    # data validations
    response_body = response.json()
    print(f"Booking details fetched by ID {booking_id}", response_body)
    assert "firstname" in response_body
    assert "lastname" in response_body



def test_GetBooking_by_name(requestContext):
    # https: // restful - booker.herokuapp.com / booking?firstname = sally & lastname = brown

    name_parms = {"firstname" : first_name,"lastname" : last_name}
    response = requestContext.get(f"{base_url}/booking",params= name_parms)

    assert response.ok
    assert response.status == 200

    # data validations
    response_body = response.json()
    print(f"Booking details fetched by name {name_parms}", response_body)

    assert len(response_body) > 0

    for item in response_body:
        assert "bookingid" in item



def test_GetBooking_by_dates(requestContext):
    # https://restful-booker.herokuapp.com/booking?checkin=2014-03-13&checkout=2025-12-21
    date_parms = {"checkin": checkin_date, "checkout": checkout_date}
    response = requestContext.get(f"{base_url}/booking", params=date_parms)

    assert response.ok
    assert response.status == 200

    # data validations
    response_body = response.json()
    print(f"Booking details fetched by Date {date_parms}", response_body)

    assert len(response_body) > 0

    for item in response_body:
        assert "bookingid" in item


#3. Create Token (Post/auth)

def test_getToken(requestContext):
    #https://restful-booker.herokuapp.com/auth
    data = Json_file("testdatas/token_request_body.json")
    response = requestContext.post(f"{base_url}/auth",data=data)

    assert response.ok
    assert response.status == 200
    response_body = response.json()
    global token
    token = response_body["token"]
    print(f"Token is", token)

    assert len(token) > 5


#4. Partial Update Booking (PATCH)
def test_partialUpdate(requestContext):
    data = Json_file("testdatas/patch_request_body.json")
    response = requestContext.patch(f"{base_url}/booking/{booking_id}",data=data,
                                    headers={"Cookie":f"token={token}"})
    assert response.ok
    assert response.status == 200
    response_body = response.json()
    print("Partially updated Response Boyd:" , response_body)
    assert response_body["firstname"] == data["firstname"]
    assert response_body["lastname"] == data["lastname"]



#5. Full Update Booking (Put)
def test_FullUpdate(requestContext):
    data = Json_file("testdatas/put_request_body.json")
    response = requestContext.put(f"{base_url}/booking/{booking_id}",data=data,
                                    headers={"Cookie":f"token={token}"})
    assert response.ok
    assert response.status == 200
    response_body = response.json()
    print("Fully updated Response Boyd:" , response_body)

    assert response_body["firstname"] == data["firstname"]
    assert response_body["lastname"] == data["lastname"]


#6. Delete the Booking (DELETE)

def test_delete(requestContext):
    #https://restful-booker.herokuapp.com/booking/4969
    response = requestContext.delete(f"{base_url}/booking/{booking_id}",
                          headers={"Cookie":f"token={token}"})
    assert response.status == 201
    print("Deleted the BookingID:" , booking_id)

    

