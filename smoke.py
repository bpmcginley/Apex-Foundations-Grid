"""Run from a clean checkout with python3 -IB smoke.py."""
import sys
from pathlib import Path
import subprocess
import hashlib

ROOT = Path(__file__).resolve().parent

def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    checks = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
    for line in checks:
        digest, rel = line.split("  ", 1)
        item = ROOT / rel
        if item.is_symlink() or not item.resolve().is_relative_to(ROOT) or hashlib.sha256(item.read_bytes()).hexdigest()!=digest:
            raise SystemExit(f"Manifest mismatch in {rel}")
    print(f"PASS | {len(checks)} release hashes", flush=True)
    subprocess.run([sys.executable,"-IB",str(ROOT/"tests/test_phase2b.py")],check=True)
    sys.path.insert(0,str(ROOT/"src"))
    import reconcile, explorer_data
    reconcile.check()
    explorer_data.check()

if __name__ == "__main__":
    main()
