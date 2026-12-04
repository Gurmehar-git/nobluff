"""Load the packaged original NoBluff backend and frontend."""
import base64
import sys
import tempfile
from zipfile import ZipFile

from workspace_bundle import PAYLOAD

bundle_file = tempfile.NamedTemporaryFile(prefix="nobluff-", suffix=".zip")
bundle_file.write(base64.b64decode(PAYLOAD))
bundle_file.flush()
sys.path.insert(0, bundle_file.name)

from hosted_app import create_hosted_app

app = create_hosted_app(ZipFile(bundle_file.name))
