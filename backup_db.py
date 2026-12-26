"""Create a private, consistent SQLite backup, even while the local server is running."""
import argparse, os, sqlite3
from pathlib import Path
from contextlib import closing
import security
from server import load_env
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('destination',help='New private directory outside the public web root')
    a=p.parse_args()
    load_env()
    src=security.data_dir()
    dst=Path(a.destination).expanduser().resolve()
    if dst.is_relative_to(security.ROOT/'public'):p.error('Destination must not be public.')
    os.umask(0o077)
    dst.mkdir(mode=0o700,parents=True,exist_ok=False)
    for name in ('accounts.sqlite3','questions-cache.sqlite3'):
        original=src/name
        if not original.is_file():continue
        with closing(sqlite3.connect(original.as_uri()+'?mode=ro',uri=True)) as source, closing(sqlite3.connect(dst/name)) as target:
            source.backup(target)
            if target.execute('PRAGMA integrity_check').fetchone()[0]!='ok':raise RuntimeError('Backup integrity check failed')
            target.commit()
        print('Saved',dst/name)
    print('Keep this backup private. It contains account data and possibly MFA setup keys.')
if __name__=='__main__':main()
