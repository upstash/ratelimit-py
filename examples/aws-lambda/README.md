### AWS Lambda

A Lambda function that allows 1 request per 10 seconds. It returns `200` when the request is allowed and `429` when it is not.

#### Build
```bash
./script.sh
```
This script installs the dependencies and generates `lambda.zip`, ready for upload.

#### Deploy
1. Create a function with the Python 3.14 runtime and upload `lambda.zip`.
2. Create a Redis database in the [Upstash Console](https://console.upstash.com/redis) and set `UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN` in the environment variables of the function.
3. Add a function URL.

#### Test
Call the function URL twice within 10 seconds to see the rate limiter in action.
