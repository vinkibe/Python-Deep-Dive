import requests

def get_location(ip_address):
    url = f"http://ip-api.com/json/{ip_address}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data["status"] == "success":
            print(f"\nIP Address   : {ip_address}")
            print(f"Country        : {data['country']}")
            print(f"Region         : {data['regionName']}")
            print(f"City           : {data['city']}")
            print(f"ZIP Code       : {data['zip']}")
            print(f"Latitude       : {data['lat']}")
            print(f"Longitude      : {data['lon']}")
            print(f"Isp            : {data['isp']}")
            print(f"Organization   : {data['org']}")
        else:
            print(f"Error: {data['message']}")
    else:
        print(f"Error: Unable to fetch data for IP address {ip_address}")
ip_address = input("Enter an IP address: ")
get_location(ip_address)