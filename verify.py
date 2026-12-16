"""Verify one public Android RU App List release. Requires Python 3.9+ and OpenSSL."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

KEY_HASH = "ec77f6c550441d419edf460076be907e712f8092608b7074d8adb663563ffc04"
PACKAGE = re.compile(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z][A-Za-z0-9_]*)+")


def check(valid, message):
    if not valid:
        raise ValueError(message)


def verify(directory, minimum=1):
    key = Path(__file__).with_name("catalog-public.pem")
    der = subprocess.check_output(["openssl", "pkey", "-pubin", "-in", str(key), "-outform", "DER"])
    check(hashlib.sha256(der).hexdigest() == KEY_HASH, "Unexpected verification key")
    path = directory / "manifest.json"
    check(path.stat().st_size <= 16384, "Manifest too large")
    envelope = json.loads(path.read_bytes())
    payload = base64.b64decode(envelope["payload"], validate=True)
    signature = base64.b64decode(envelope["signature"], validate=True)
    with tempfile.TemporaryDirectory() as work:
        sig = Path(work) / "signature.der"
        sig.write_bytes(signature)
        subprocess.run(["openssl", "dgst", "-sha256", "-verify", str(key),
                        "-signature", str(sig)], input=payload, check=True, stdout=subprocess.DEVNULL)
    meta = json.loads(payload)
    version = meta["version"]
    check(meta["format"] == "chami-routing-v1" and type(version) is int
          and minimum <= version < 2**63, "Unsupported or outdated snapshot")
    path = directory / f"{version}.tsv"
    check(path.stat().st_size == meta["size"] <= 4 * 1024 * 1024, "Incorrect file size")
    data = path.read_bytes()
    check(hashlib.sha256(data).hexdigest() == meta["sha256"], "Incorrect TSV digest")
    packages = set()
    pairs = 0
    for i, line in enumerate(data.decode("utf-8").splitlines(), 1):
        package, _, certs = line.partition("\t")
        keys = certs.split(" ")
        check(len(package) <= 255 and PACKAGE.fullmatch(package) and package not in packages
              and 1 <= len(keys) <= 16 and len(set(keys)) == len(keys)
              and all(re.fullmatch("[0-9a-f]{64}", k) for k in keys), f"Invalid TSV row {i}")
        packages.add(package)
        pairs += len(keys)
    check(0 < len(packages) == meta["packages"] <= 30000, "Incorrect package count")
    return version, len(packages), pairs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path.cwd())
    parser.add_argument("--min-version", type=int, default=1, help="Reject older snapshots")
    args = parser.parse_args()
    try:
        version, count, pairs = verify(args.directory, args.min_version)
    except (OSError, KeyError, TypeError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Verification failed: {error}\n")
    print(f"Verified {version}.tsv | packages {count} | package-certificate pairs {pairs}")
