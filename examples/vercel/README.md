### Vercel Python Function

A [Vercel Function](https://vercel.com/docs/functions/runtimes/python) that allows 5 requests per 5 seconds. It returns `200` when the request is allowed and `429` when it is not.

#### Run
Create a Redis database in the [Upstash Console](https://console.upstash.com/redis), then deploy with the [Vercel CLI](https://vercel.com/docs/cli):
```bash
vercel link
vercel env add UPSTASH_REDIS_REST_URL
vercel env add UPSTASH_REDIS_REST_TOKEN
vercel deploy
```

#### Test
Send more than 5 requests within 5 seconds to the deployment URL to see the rate limiter in action.
