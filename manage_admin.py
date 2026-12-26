"""Run only on the server, using its Python and private SQLite database."""
import argparse
import getpass
import secrets
import base64, os, security
from urllib.parse import quote
from contextlib import closing
import auth

def main():
    p=argparse.ArgumentParser(description='Manage local CodeAndOS account privileges.')
    p.add_argument('action',choices=['grant','revoke','reset-password','list','enable-mfa','disable-mfa'])
    p.add_argument('username',nargs='?')
    args=p.parse_args()
    from server import load_env
    load_env()
    # Match server environment when a service data directory is configured.
    auth.DB=security.data_dir()/'accounts.sqlite3' if os.environ.get('CODEANDOS_DATA_DIR') else auth.DB
    with closing(auth.db()) as c:
        if args.action=='list':
            for name,role,blocked in c.execute('SELECT name,role,disabled FROM accounts ORDER BY name'):
                print(name,role,'blocked' if blocked else 'active')
            return
        if not args.username:p.error('username required')
        key=args.username.strip().casefold()
        row=c.execute('SELECT name,role,disabled FROM accounts WHERE key=?',(key,)).fetchone()
        if not row:p.error('Account not found. Register first.')
        if args.action=='enable-mfa':
            if row[1]!='admin':p.error('Grant admin role first.')
            secret=base64.b32encode(secrets.token_bytes(20)).decode()
            c.execute('UPDATE accounts SET totp_secret=?,totp_last=-1 WHERE key=?',(secret,key))
            print('Add this setup key to an authenticator app (time-based, six digits): '+secret+'\nKeep it private.')
        elif args.action=='disable-mfa':
            if security.production():p.error('MFA is required in production.')
            c.execute('UPDATE accounts SET totp_secret=NULL,totp_last=-1 WHERE key=?',(key,))
        elif args.action=='reset-password':
            password=getpass.getpass('New password: ')
            if not 8<=len(password)<=128 or password!=getpass.getpass('Repeat password: '):p.error('Passwords must match and contain 8–128 characters.')
            salt=secrets.token_bytes(16)
            c.execute('UPDATE accounts SET salt=?,digest=? WHERE key=?',(salt,auth.digest(password,salt),key))
        else:
            if args.action=='grant' and row[2]:p.error('Blocked account; unblock before granting admin.')
            c.execute('UPDATE accounts SET role=? WHERE key=?',('admin' if args.action=='grant' else 'user',key))
        c.execute('DELETE FROM sessions WHERE account=?',(key,))
        c.execute('INSERT INTO admin_audit(actor,target,action,created_at) VALUES(?,?,?,?)',('server-cli',key,args.action,auth.now()))
        c.commit()
        print(f'{args.action}: {row[0]} — sign in again.')
if __name__=='__main__':main()
