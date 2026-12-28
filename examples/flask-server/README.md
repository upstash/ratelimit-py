### Simple Flask Server

#### Run
Create a Redis database in the [Upstash Console](https://console.upstash.com/redis), then:
```bash
export UPSTASH_REDIS_REST_URL="..."
export UPSTASH_REDIS_REST_TOKEN="..."

pip3 install flask upstash-ratelimit
flask --app hello run
```

#### Test
Send requests to http://localhost:5000/request to see the rate limiter in action. The first 2 requests in a 40 second window return at once. The next ones wait up to 10 seconds for the window to reset before they are denied.
