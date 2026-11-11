# APIs act as a messenger or contract, allowing one application to request services or data from another without needing to understand its internal workings.  They define standardized rules for requests and responses, facilitating data exchange and integration between software components, such as a mobile app and a remote server.
# The API endpoint returns current weather conditions for a specific location with core meteorological parameters such as temperature, pressure, humidity etc

import requests
import os
from dotenv import load_dotenv

def main():
    load_dotenv()

    api_key = os.getenv('API')

    base_url = "https://api.openweathermap.org/data/2.5/weather"
    query_params = {
        "q" : "",
        "appid" : api_key,
        "units" : "metric"
        }

    query_params["q"] = input("enter the city name:")

    try:
        response = requests.get(base_url,params=query_params,timeout=10)           #sends req to specific url

        if response.status_code == 200:
            data = response.json()                                  #json response from url
            print("City:",data['name'])
            print("Temperature:",data['main']['temp'])
            print(f"Condition:{data['weather'][0]['description']}")
            print(f"It is {data['main']['temp']:.1f} in {data['name'].title()} with {data['weather'][0]['description']}")
        else:
            print(f"Error: {response.status_code}")
            print(response.json().get("message","unknown error"))
    except requests.exceptions.RequestException as e:
        print("Network error! please check your internet connection")

if __name__ == "__main__":
    main()


    """

1. API ENDPOINT & URL CONSTRUCTION
- An API endpoint is just a specific URL that returns data instead of a webpage.
- Base URL: https://api.openweathermap.org/data/2.5/weather
- You build a request by combining the Base URL with Query Parameters.
- The "?" in a URL marks the start of the query string.
- The "&" separates multiple parameters.
  Example: base_url?q=London&appid=12345&units=metric

2. USING THE `requests` LIBRARY
- Import: `import requests`
- The standard way to fetch data: `requests.get(url, params=dict)`
- Why use the `params` dictionary instead of f-strings in the URL?
    - The `requests` library automatically encodes your parameters.
    - It handles spaces, special characters, and formatting for you.
    - e.g., `params={"q": "New York"}` safely turns into `q=New+York` behind the scenes.
- Always add a `timeout=10` parameter to your request. This prevents your CLI from freezing forever if the API server is slow.

3. HTTP RESPONSES & STATUS CODES
- `response.status_code`: Tells you if the request succeeded. 
    - 200 = OK (Success)
    - 404 = Not Found (Usually means bad city name)
    - 401 = Unauthorized (Bad API key)
- `response.json()`: Takes the raw JSON text from the server and converts it into a Python Dictionary.
- `response.text`: Gives you the raw JSON string (good for debugging, bad for extracting data).

4. PARSING NESTED JSON
- API responses are deeply nested. JSON Objects become Python Dicts, and JSON Arrays become Python Lists.
- To extract data, you chain keys and list indices:
    - City Name: `data['name']`
    - Temperature: `data['main']['temp']` (Dict inside a Dict)
    - Weather: `data['weather'][0]['description']` (List inside a Dict -> MUST use [0] to get the first item!)
- Tip: Use `.get("key_name")` instead of `["key_name"]` on dictionaries if you aren't sure the key exists, to prevent KeyError crashes.

5. DEFENSIVE PROGRAMMING (Error Handling)
- Handle HTTP Errors: Use `if response.status_code == 200:` to parse data. Add an `else:` to catch bad city names and print the API's error message.
- Handle Network Errors: Wrap `requests.get()` in a `try...except requests.exceptions.RequestException:` block to catch no-internet or timeout errors. 

6. PYTHON BEST PRACTICES USED HERE
- F-strings: `print(f"{temp:.1f}")` formats floats to 1 decimal place.
- `.title()`: Capitalizes strings (e.g., "london" -> "London").
- `def main():` and `if __name__ == "__main__":`: Wraps the script so it runs only when executed directly.
"""