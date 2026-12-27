"""GitHub and CNB public releases. Fixed asset names, Ed25519 signed envelope, no user tokens."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from packaging.version import Version
import hashlib, json, re, os, queue, threading, time
from http.client import HTTPException
from urllib.error import HTTPError

SOURCES={'auto':'自动选择','cnb':'国内 · CNB','github':'GitHub'}

def channel(version):
    if not re.fullmatch(r'(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}(?:-beta\.[1-9]\d*)?',version):
        raise ValueError('版本号无效')
    return 'beta' if '-beta.' in version else 'stable'

def encode(data):
    return json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()

def request(url,offset=0,*,end=None,timeout=20):
    headers={'User-Agent':'SVWB-DailyUpdater/1','Accept-Encoding':'identity'}
    if offset or end is not None:headers['Range']=f'bytes={offset}-'+('' if end is None else str(end))
    r=urlopen(Request(url,headers=headers),timeout=timeout)
    if urlparse(r.url).scheme!='https':
        r.close()
        raise ValueError('仅允许 HTTPS')
    return r

def read_json(url):
    with request(url) as r:
        body=r.read(1024*1024+1)
    if len(body)>1024*1024:raise ValueError('更新信息过大')
    return json.loads(body)

def latest_tag(cfg,read=read_json):
    repo=cfg['repo']
    if not repo:return
    if not re.fullmatch(r'[\w.-]+/[\w.-]+',repo) or '..' in repo:raise ValueError('更新仓库无效')
    track=channel(cfg['version'])
    endpoint='https://api.github.com/repos/'+repo+'/releases'
    releases=[read(endpoint+'/latest')] if track=='stable' else read(endpoint+'?per_page=30')
    found=[]
    for entry in releases:
        tag=entry['tag_name']
        if entry['draft'] or entry['prerelease']!=(track=='beta') or not tag.startswith('v'):continue
        try:
            if channel(tag[1:])!=track or Version(tag[1:])<=Version(cfg['version']):continue
        except ValueError:continue
        if any(a['name']=='update.json' for a in entry['assets']):found.append(tag)
    if found:
        return max(found,key=lambda t:Version(t[1:]))

def _github(cfg,read):
    repo=cfg['repo']
    tag=latest_tag(cfg,read)
    if tag:
        base='https://github.com/'+repo+'/releases/download/'+tag+'/'
        return verified(cfg,tag,read(base+'update.json')),base

def mirror(repo):
    if not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*(?:/[A-Za-z0-9_-][A-Za-z0-9_.-]*)+',repo) or '..' in repo:
        raise ValueError('CNB 仓库地址无效')
    return 'https://cnb.cool/'+repo+'/-/releases/download/'

def _cnb(cfg,read):
    if not cfg.get('cnb') or channel(cfg['version'])!='stable':
        raise ValueError('此版本未配置 CNB 镜像')
    prefix=mirror(cfg['cnb'])
    envelope=read(prefix+'stable-update/update.json')
    tag='v'+envelope['release']['version']
    item=verified(cfg,tag,envelope,allow_older=True)
    if Version(item['version'])>Version(cfg['version']):
        return item,prefix+tag+'/'

def _parallel(jobs,timeout):
    completed=queue.Queue()
    def run(key,fn):
        try:completed.put((key,fn(),None))
        except Exception as exc:completed.put((key,None,exc))
    until=time.monotonic()+timeout
    for key,fn in jobs.items():threading.Thread(target=run,args=(key,fn),daemon=True).start()
    for _ in jobs:
        try:yield completed.get(timeout=max(0,until-time.monotonic()))
        except queue.Empty:break

def find_release(cfg,read=read_json,*,source='auto'):
    if source not in SOURCES:raise ValueError('未知更新源')
    if source=='cnb':return _cnb(cfg,read)
    if source=='github' or not cfg.get('cnb') or channel(cfg['version'])!='stable':
        return _github(cfg,read)
    jobs={'github':lambda:_github(cfg,read),'cnb':lambda:_cnb(cfg,read)}
    valid=[]; errors=[]
    for key,result,error in _parallel(jobs,8):
        if error is None:valid.append(result)
        else:errors.append(error)
    if not valid:raise OSError('两个更新源都不可用，请稍后重试') from (errors[0] if errors else None)
    updates=[u for u in valid if u]
    if not updates:return None
    item,base=max(updates,key=lambda u:Version(u[0]['version']))
    if any(i['version']==item['version'] and i!=item for i,b in updates):
        raise ValueError('同版更新清单不一致，已停止下载')
    # Always request the exact signed version, even if one index is stale.
    tag='v'+item['version']+'/'
    bases=[base]
    for candidate in (mirror(cfg['cnb'])+tag,'https://github.com/'+cfg['repo']+'/releases/download/'+tag):
        if candidate not in bases:bases.append(candidate)
    return item,tuple(bases)

def verified(cfg,tag,envelope,*,allow_older=False):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    m=envelope['release']
    Ed25519PublicKey.from_public_bytes(bytes.fromhex(cfg['public'])).verify(bytes.fromhex(envelope['signature']),encode(m))
    v=m['version']
    if (m['product']!='svwb-daily' or m['repo']!=cfg['repo'] or tag!='v'+v
        or channel(v)!=channel(cfg['version']) or (not allow_older and Version(v)<=Version(cfg['version']))):
        raise ValueError('版本或更新通道不匹配')
    name='Update' if m['runtime']==cfg['runtime'] and 'Update' in m else 'Setup'
    item=m[name]
    if not 0<item['size']<2**31 or not re.fullmatch('[0-9a-f]{64}',item['sha256']):
        raise ValueError('更新文件信息无效')
    return dict(**item,version=v,file='SVWB-Daily-'+name+'.exe')

def _order(bases,item,get):
    if len(bases)==1:return bases
    def probe(base):
        n=min(256*1024,item['size'])
        with get(base+item['file'],end=n-1,timeout=4) as f:
            if len(f.read(n))!=n:raise ValueError('测速响应不完整')
    # Completion order includes DNS, connection, redirects and first 256 KiB.
    for key,_,error in _parallel({b:lambda b=b:probe(b) for b in bases},5):
        if error is None:return (key,)+tuple(b for b in bases if b!=key)
    return bases

def _matches(path,item):
    if not path.exists() or path.stat().st_size!=item['size']:return False
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()==item['sha256']

class Damaged(ValueError):pass

def _receive(url,part,item,get,progress,alternate):
    offset=part.stat().st_size if part.exists() else 0
    total=item['size']
    try:
        response=get(url,offset) if offset else get(url)
    except HTTPError as exc:
        if not offset or exc.code!=416:raise
        exc.close()
        response=get(url)
    with response as src:
        status=getattr(src,'status',200)
        headers=getattr(src,'headers',{})
        if status==206:
            if headers.get('Content-Range')!=f'bytes {offset}-{total-1}/{total}':
                raise ValueError('续传位置与更新清单不符')
        elif status==200:
            # Server ignored Range. Never append a full response to a prefix.
            offset=0
        else:raise ValueError('下载响应异常')
        length=headers.get('Content-Length')
        if length is not None and int(length)!=total-offset:raise ValueError('下载长度与清单不符')
        if progress:progress(offset,total)
        started=time.monotonic()
        size=offset
        with part.open('ab' if offset else 'wb') as out:
            while block:=src.read(256*1024):
                size+=len(block)
                if size>total:raise Damaged('文件过大')
                out.write(block)
                if progress:progress(size,total)
                if alternate and size<total and time.monotonic()-started>=10 and size-offset<(time.monotonic()-started)*64*1024:
                    raise OSError('下载速度过慢')
    if size!=total:raise ValueError('下载中断，已保留进度')
    if not _matches(part,item):raise Damaged('更新包校验失败')

def download(update,cache,get=request,*,progress=None,route=None):
    item,base=update
    cache.mkdir(exist_ok=True,parents=True)
    final=cache/(item['version']+'-'+item['file'])
    part=cache/(final.name+'.'+item['sha256']+'.part')
    if _matches(final,item):return final
    total=item['size']
    if part.exists() and part.stat().st_size>=total:
        if _matches(part,item):
            os.replace(part,final)
            return final
        part.unlink()
    bases=_order((base,) if isinstance(base,str) else base,item,get)
    for i,url in enumerate(bases):
        if route:route('cnb' if urlparse(url).hostname=='cnb.cool' else 'github')
        resumed=part.exists() and part.stat().st_size>0
        try:
            _receive(url+item['file'],part,item,get,progress,i+1<len(bases))
        except (OSError,ValueError,HTTPException) as exc:
            if isinstance(exc,Damaged):part.unlink(missing_ok=True)
            if i+1<len(bases):continue
            if not resumed or not isinstance(exc,Damaged):raise
            # A prefix from the previous connection may itself be corrupt.
            try:_receive(url+item['file'],part,item,get,progress,False)
            except Damaged:
                part.unlink(missing_ok=True)
                raise
        os.replace(part,final)
        return final
