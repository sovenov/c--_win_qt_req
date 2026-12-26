"""Build optional command-line translation tools from verified Qt sources in a fresh workspace."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tarfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from package_sdk import ROOT, QT, pinned, write_member, digest


def build(work):
    sdk = ROOT/'sdk'
    catalog = json.loads((sdk/'manifest.json').read_bytes())['files']
    work.mkdir(parents=True, exist_ok=False)
    source = sdk/catalog['qttools']['path']
    pinned(source, QT['qttools'])
    with tarfile.open(source) as tar:
        tar.extractall(work, filter='data')
    tools = work/'qttools-everywhere-src-5.15.19'
    kit = work/'kit'
    entry = catalog['x64-software-static']
    archive = sdk/entry['path']
    pinned(archive, entry['sha256'])
    with ZipFile(archive) as z:
        z.extractall(kit)
    out = work/'build'
    subprocess.run(['cmake','-S',HERE,'-B',out,'-G','Ninja','-DCMAKE_BUILD_TYPE=Release',
                    '-DKIT='+kit.as_posix(),'-DTOOLS='+tools.as_posix()], check=True)
    subprocess.run(['cmake','--build',out,'--parallel','4'], check=True)
    artifact = work/'linguist-5.15.19.zip'
    with ZipFile(artifact,'x') as z:
        for name in ('lupdate','lrelease'):
            executable = out/(name+'.exe')
            result = subprocess.check_output([executable,'-version'], stderr=subprocess.STDOUT)
            if b'5.15.19' not in result:
                raise ValueError('wrong Qt version')
            data = executable.read_bytes()
            if b':/users/' in data.lower().replace(b'\0',b'').replace(b'\\',b'/'):
                raise ValueError('build path found in '+name)
            write_member(z,executable.name,data)
        for item in sorted(tools.glob('LICENSE*')):
            write_member(z,'licenses/qttools/'+item.name,item.read_bytes())
        for item in sorted((kit/'licenses/qtbase').glob('LICENSE*')):
            write_member(z,'licenses/qtbase/'+item.name,item.read_bytes())
        write_member(z,'README.txt',(HERE/'README.txt').read_bytes())
    print(artifact,artifact.stat().st_size,digest(artifact.read_bytes()))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('work',type=Path)
    build(cli.parse_args().work.resolve())
