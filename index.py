from http.server import BaseHTTPRequestHandler

SMILEY = "\033[2J\033[H\n" + \
"\033[38;5;226m           . . . . . . .           \033[0m\n" + \
"\033[38;5;226m        .                .        \033[0m\n" + \
"\033[38;5;226m      .                   .      \033[0m\n" + \
"\033[38;5;226m     .                     .     \033[0m\n" + \
"\033[38;5;226m    .    \033[38;5;51m██\033[38;5;226m           \033[38;5;51m██\033[38;5;226m    .   \033[0m\n" + \
"\033[38;5;226m    .                        .   \033[0m\n" + \
"\033[38;5;226m    .                        .   \033[0m\n" + \
"\033[38;5;226m    .  \033[38;5;196m*\033[38;5;226m                 \033[38;5;196m*\033[38;5;226m   .   \033[0m\n" + \
"\033[38;5;226m    .   \033[38;5;196m*\033[38;5;226m               \033[38;5;196m*\033[38;5;226m    .   \033[0m\n" + \
"\033[38;5;226m    .     \033[38;5;196m* * * * * * *\033[38;5;226m     .   \033[0m\n" + \
"\033[38;5;226m     .                     .     \033[0m\n" + \
"\033[38;5;226m      .                   .      \033[0m\n" + \
"\033[38;5;226m        .               .        \033[0m\n" + \
"\033[38;5;226m           . . . . . . .           \033[0m\n\n" + \
"\033[1m\033[38;5;213m        ✨ I believe in you! ✨        \033[0m\n\n"

HTML = """<!DOCTYPE html>
<html>
<head>
    <title>I believe in you!</title>
    <style>
        body { background: #1a1a2e; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        pre { color: #f0e68c; font-size: 1.4rem; text-align: center; font-family: monospace; line-height: 1.8; }
        .msg { color: #da70d6; font-weight: bold; font-size: 1.6rem; }
    </style>
</head>
<body>
<pre>
           . . . . . . .
        .                .
      .                   .
     .                     .
    .    ██           ██    .
    .                        .
    .                        .
    .  *                 *   .
    .   *               *    .
    .     * * * * * * *     .
     .                     .
      .                   .
        .               .
           . . . . . . .

<span class="msg">✨ I believe in you! ✨</span>
</pre>
</body>
</html>"""


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        user_agent = self.headers.get("User-Agent", "")

        if any(client in user_agent.lower() for client in ["curl", "wget", "httpie"]):
            body = SMILEY.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
        else:
            body = HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")

        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
