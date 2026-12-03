import argparse

from .server import make_server


def main():
    parser = argparse.ArgumentParser(description="Field Inspection Sync local scaffold")
    parser.add_argument("--version", action="version", version="0.1.0")
    subcommands = parser.add_subparsers(dest="command", required=True)
    serve = subcommands.add_parser("serve", help="Start the loopback scaffold server")
    serve.add_argument("--port", type=int, default=8822)
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535")

    with make_server(args.port) as server:
        print(f"http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
