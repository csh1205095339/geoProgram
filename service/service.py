from requests import Response

class Service:
    def __init__(self):
        pass

    def chat(self, message: str, thinking_enabled: int, search_enabled: int):
        pass

    def handle_response(self, response) -> Response:
        if response.status_code == 200:
            return response
        else:
            raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
