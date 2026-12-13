"""Regression checks for the exact image/listing findings reported by the portal."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from check_package import check

SOURCE = Path(__file__).resolve().parents[1]


class DirectoryPackagePolicyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in ('plugins', '.claude-plugin'):
            shutil.copytree(SOURCE / name, self.root / name)
        for name in ('README.md', 'LICENSE'):
            shutil.copyfile(SOURCE / name, self.root / name)
        subprocess.run(['git', 'init', '-q'], cwd=self.root, check=True, capture_output=True)
        self.package = self.root / 'plugins/motivs'
        self.manifest = self.package / '.claude-plugin/plugin.json'

    def run_check(self):
        subprocess.run(['git', 'add', '--all'], cwd=self.root, check=True, capture_output=True)
        with redirect_stdout(io.StringIO()):
            check(self.root)

    def test_metadata_only_icon_package_is_valid(self):
        self.run_check()

    def test_legacy_icon_path_is_rejected(self):
        old = self.package / 'assets/logo.png'
        old.parent.mkdir(exist_ok=True)
        (self.package / '.claude-plugin/icon.png').rename(old)
        manifest = json.loads(self.manifest.read_text())
        manifest['icon'] = './assets/logo.png'
        self.manifest.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, 'listing icon must use'):
            self.run_check()

    def test_code_or_document_image_reference_is_rejected(self):
        readme = self.package / 'README.md'
        for snippet in ('\n```sh\npython .claude-plugin/icon.png\n```\n',
                        '\n![Motivs](.claude-plugin/icon.png)\n'):
            with self.subTest(snippet=snippet):
                original = readme.read_text()
                readme.write_text(original + snippet)
                with self.assertRaisesRegex(ValueError, 'referenced only by manifest metadata'):
                    self.run_check()
                readme.write_text(original)

    def test_listing_urls_are_required_and_https(self):
        original = self.manifest.read_text()
        for key in ('documentationUrl', 'supportUrl', 'privacyPolicyUrl', 'termsOfServiceUrl'):
            for value in (None, 'http://example.test'):
                with self.subTest(key=key, value=value):
                    manifest = json.loads(original)
                    if value is None:
                        del manifest[key]
                    else:
                        manifest[key] = value
                    self.manifest.write_text(json.dumps(manifest))
                    with self.assertRaisesRegex(ValueError, f'HTTPS {key}'):
                        self.run_check()
        self.manifest.write_text(original)

    def test_corrupt_image_is_rejected(self):
        (self.package / '.claude-plugin/icon.png').write_bytes(b'not a PNG')
        with self.assertRaisesRegex(ValueError, 'image content does not match type'):
            self.run_check()

    def test_executable_files_do_not_return_to_the_installed_package(self):
        helper = self.package / 'helper.py'
        helper.write_text('print("should not ship")\n')
        helper.chmod(0o755)
        with self.assertRaisesRegex(ValueError, 'executable file mode'):
            self.run_check()


if __name__ == '__main__':
    unittest.main()
