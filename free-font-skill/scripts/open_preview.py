"""Open the bundled chooser; optionally serve it on loopback for an Agent browser."""
import argparse
from functools import partial
import http.server
from pathlib import Path
import webbrowser

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serve', action='store_true')
    parser.add_argument('--port', type=int, default=0)
    parser.add_argument('--no-open', action='store_true')
    args = parser.parse_args()
    if not args.serve:
        url = (ROOT / 'index.html').as_uri()
        print(url, flush=True)
        if not args.no_open:
            webbrowser.open(url, new=2)
        return
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(('127.0.0.1', args.port), handler)
    url = 'http://127.0.0.1:' + str(server.server_port) + '/index.html'
    print(url, flush=True)
    if not args.no_open:
        webbrowser.open(url, new=2)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
