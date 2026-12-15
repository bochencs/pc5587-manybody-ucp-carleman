from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from subprocess import run, PIPE, STDOUT
from tempfile import TemporaryDirectory


def verify():
    root = Path(__file__).resolve().parent
    names = ('README.md', 'main.pdf', 'main.tex', 'verify.py')
    manifest = ''.join(
        f'{sha256((root / name).read_bytes()).hexdigest()}  {name}\n'
        for name in names
    )
    if manifest != (root / 'SHA256SUMS').read_text():
        raise SystemExit('Manifest mismatch')
    with TemporaryDirectory() as directory:
        build = Path(directory)
        copyfile(root / 'main.tex', build / 'main.tex')
        for _ in range(3):
            result = run(
                ['pdflatex', '-no-shell-escape', '-halt-on-error',
                 '-interaction=nonstopmode', 'main.tex'],
                cwd=build, stdout=PIPE, stderr=STDOUT, text=True,
            )
            if result.returncode:
                raise SystemExit(result.stdout)
        log = (build / 'main.log').read_text()
        for marker in ('Warning', 'Overfull', 'Underfull', 'Missing character'):
            if marker in log:
                raise SystemExit(f'Final TeX log contains {marker}')
        if (build / 'main.pdf').read_bytes() != (root / 'main.pdf').read_bytes():
            raise SystemExit('PDF differs; check TeX version and fonts')
    print('Manifest, final TeX log and byte-identical PDF rebuild passed.')


if __name__ == '__main__':
    verify()
