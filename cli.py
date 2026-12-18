import argparse, json
from clientbridge.api_client import ApiClient, ApiClientError
def main():
    parser=argparse.ArgumentParser(description="Fetch live weather for a city.")
    parser.add_argument("city",nargs="?",default="Chennai")
    args=parser.parse_args()
    try:
        client=ApiClient()
        print(json.dumps(client.get_current_weather(args.city),indent=2))
        print(json.dumps(client.get_forecast(args.city,3),indent=2))
    except ApiClientError as exc:
        parser.exit(1,f"ClientBridge: {exc}\n")
if __name__=="__main__": main()
