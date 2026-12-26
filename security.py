"""Local defaults; explicitly configured trusted HTTPS proxy mode for staged deployment."""
import os,time,threading,base64,hmac,hashlib,struct,ipaddress
from collections import defaultdict,deque
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def production():return os.environ.get('CODEANDOS_ENV','local')=='production'
def port():return int(os.environ.get('CODEANDOS_PORT','8000'))
def data_dir():
    p=Path(os.environ.get('CODEANDOS_DATA_DIR',str(ROOT))).expanduser().resolve()
    p.mkdir(parents=True,exist_ok=True,mode=0o700)
    return p
def origin(host):
    return ('https://' if production() else 'http://')+host
def allowed_hosts(port):
    if production():
        return {x.strip().lower() for x in os.environ.get('CODEANDOS_ALLOWED_HOSTS','').split(',') if x.strip()}
    return {f'127.0.0.1:{port}',f'localhost:{port}'}
def client_ip(peer,headers):
    """Accept the *single overwritten* forwarded address only from our configured loopback proxy."""
    source=ipaddress.ip_address(peer)
    if production() and os.environ.get('CODEANDOS_TRUST_LOOPBACK_PROXY')=='1' and source.is_loopback:
        # Reject duplicate headers and chains; nginx MUST overwrite rather than append.
        values=headers.get_all('X-Forwarded-For',[]) if hasattr(headers,'get_all') else [headers.get('X-Forwarded-For','')]
        if len(values)!=1:raise ValueError('Invalid proxy client address')
        try:return str(ipaddress.ip_address(values[0].strip()))
        except ValueError:raise ValueError('Invalid proxy client address') from None
    return str(source)
def cookie_flags():return '; Secure' if production() else ''
_lock=threading.Lock()
_windows={}
def limited(key,limit,seconds):
    # Bounded in-memory limiter per process. Deploy with one worker; proxy adds IP limits.
    now=time.monotonic()
    with _lock:
        if len(_windows)>10000:
            for k,(period,v) in list(_windows.items()):
                if not v or now-v[-1]>period:_windows.pop(k,None)
            # Fail closed if a large volume of active keys remains.
            if len(_windows)>10000 and key not in _windows:return True
        window=_windows.setdefault(key,(seconds,deque()))[1]
        while window and now-window[0]>=seconds:window.popleft()
        if len(window)>=limit:return True
        window.append(now)
        return False
def totp_counter(secret,code,now=None):
    if not isinstance(code,str) or len(code)!=6 or not code.isascii() or not code.isdigit():return None
    key=base64.b32decode(secret,casefold=True)
    center=int(time.time() if now is None else now)//30
    for n in (center,center-1,center+1):
        raw=hmac.new(key,struct.pack('>Q',n),hashlib.sha1).digest()
        offset=raw[-1]&15
        expected=f'{(int.from_bytes(raw[offset:offset+4],"big")&0x7fffffff)%1000000:06d}'
        if hmac.compare_digest(expected,code):return n
    return None
