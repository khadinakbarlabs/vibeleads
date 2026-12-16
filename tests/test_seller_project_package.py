"""Both connector archives hold the complete thin connector plugin."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from package_distribution import write_connector


class ConnectorPackageTest(unittest.TestCase):
    def test_connector_archives_point_to_the_vibeleads_server(self):
        with tempfile.TemporaryDirectory() as folder:
            archives = write_connector(Path(folder))
            self.assertEqual(len(archives), 2)
            for path in archives:
                with ZipFile(path) as archive:
                    names = archive.namelist()
                    prefix = "vibeleads/" if names[0].startswith("vibeleads/") else ""
                    for name in ("plugin.json", "mcp.json", "assets/logo.png", "assets/composer-icon.png", "skills/vibeleads/SKILL.md"):
                        self.assertIn(prefix + name, names)
                    self.assertFalse(any(name.endswith(".app.json") for name in names))
                    servers = json.loads(archive.read(prefix + "mcp.json"))["mcpServers"]
                    self.assertEqual(servers["vibeleads"]["url"], "https://www.vibeleads.app/mcp")
