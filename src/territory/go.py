from os import environ
from pathlib import Path
from subprocess import check_call


GO_SCANNER_PACKAGE = 'github.com/territory-dev/territory-go-scanner/cmd/territory-go-scanner@main'


class Lang:
    def prepare_package(self, package):
        self.package = package
        self.uim_dir = package.temp_dir / 'uim'
        self._run_go_scanner(package.repo_root, self.uim_dir, package.index_system)

    def add_to_tar_file(self, package, output):
        output.add(self.uim_dir, arcname=package.repo_root / '.territory/uim')

    def add_to_meta(self, meta):
        meta['lang'] = 'go'

    def _run_go_scanner(self, scan_dir: Path, uim_output_dir: Path, system: bool):
        scanner_path = environ.get('GOSCAN_PATH')
        if scanner_path:
            cmd = [scanner_path]
        else:
            cmd = ['go', 'run', GO_SCANNER_PACKAGE]
        if system:
            cmd.append('--system')
        cmd.extend([
            str(scan_dir),
            str(uim_output_dir)
        ])
        check_call(cmd)
