import json

from jsonschema import validate, ValidationError
from playwright.sync_api import Playwright


def validateJsonSchema(responseBody, schema):
    try:
        validate(instance=responseBody, schema=schema)
        print("Schema validation sucessfull...")
        return True

    except ValidationError as e:
        print("Schema validation failed...")
        return False


def test_jsonSchema(playwright: Playwright):
    request_context = playwright.request.new_context()
    response = request_context.get("https://restful-booker.herokuapp.com/booking/611")
    assert response.ok
    response_body = response.json()
    print(response_body)

    json_file = open("testdatas/schema.json", 'r')
    schema = json.load(json_file)


    is_valida = validateJsonSchema(response_body, schema)
    assert is_valida
    request_context.dispose()