import json
from client import ApiClient, parse


def lambda_handler(event, context):
    # Function URL passes query string params here
    params = (event or {}).get("queryStringParameters") or {}
    try:
        client = ApiClient()
        client.warm_up()
        data = parse(client.get(params))
        return {"statusCode": 200,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps(data)}
    except Exception as e:
        return {"statusCode": 502, "body": json.dumps({"error": str(e)})}
