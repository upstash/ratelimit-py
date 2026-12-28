from http.server import BaseHTTPRequestHandler

from upstash_redis import Redis

from upstash_ratelimit import FixedWindow, Ratelimit

ratelimit = Ratelimit(
    redis=Redis.from_env(allow_telemetry=False),
    limiter=FixedWindow(max_requests=5, window=5),
)


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        response = ratelimit.limit("global")
        self.send_response(200 if response.allowed else 429)
        self.send_header("Content-type", "text/plain")
        self.send_header("X-Ratelimit-Limit", str(response.limit))
        self.send_header("X-Ratelimit-Remaining", str(response.remaining))
        self.send_header("X-Ratelimit-Reset", str(response.reset))
        self.end_headers()

        body = "Hello!" if response.allowed else "Come back later!"
        self.wfile.write(body.encode("utf-8"))
