import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import build_opener, ProxyHandler

from field_inspection_sync.server import make_server


class ScaffoldTest(unittest.TestCase):
    def test_scaffold_serves_the_loopback_page(self):
        with make_server(0) as server:
            self.assertEqual(server.server_address[0], "127.0.0.1")
            worker = threading.Thread(target=server.serve_forever)
            worker.start()
            try:
                base = f"http://127.0.0.1:{server.server_port}"
                client = build_opener(ProxyHandler({}))
                with client.open(base + "/", timeout=5) as reply:
                    self.assertIn(b"Field Inspection Sync", reply.read())
                with client.open(base + "/tokens.css", timeout=5) as reply:
                    self.assertIn(b"--primary", reply.read())
                with client.open(base + "/health", timeout=5) as reply:
                    self.assertEqual(json.load(reply), {"status": "scaffold"})
                with self.assertRaises(HTTPError) as missing:
                    client.open(base + "/unlisted", timeout=5)
                self.assertEqual(missing.exception.code, 404)
            finally:
                server.shutdown()
                worker.join(timeout=5)
