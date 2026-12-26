"""Pack only the local licensed compiler and Windows SDK for personal use."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED


def assemble(ms, target):
    manifest=json.loads((ms/"toolchain.json").read_bytes())
    if target.exists() or target.suffix.lower() != ".zip":
        raise ValueError("Choose an unused zip path outside version control")
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        out=Path(tmp)/"private.zip"
        with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=3) as z:
            prefix="sdk/"
            for name in ["PRIVATE.txt","toolchain.json",*manifest["files"]]:
                if any(c in name for c in "\\:") or any(p in ("",".","..") for p in name.split("/")):
                    raise ValueError("Unexpected path")
                path=(ms/name).resolve(strict=True)
                if not path.is_relative_to(ms.resolve()):
                    raise ValueError("Outside private root")
                data=path.read_bytes()
                if name in manifest["files"] and hashlib.sha256(data).hexdigest()!=manifest["files"][name]:
                    raise ValueError("Changed private toolchain: "+name)
                info=ZipInfo(prefix+"ms/"+name,(2026,1,1,0,0,0))
                z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=3)
        with ZipFile(out) as z:
            invalid=z.testzip()
            if invalid is not None:
                raise ValueError("Invalid ZIP entry "+invalid)
        out.rename(target)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination",type=Path)
    cli.add_argument("--ms",type=Path,default=Path(__file__).resolve().parents[1]/"sdk/ms")
    cli.add_argument("--for-own-build-devices",action="store_true",required=True)
    args=cli.parse_args()
    assemble(args.ms,args.destination)
