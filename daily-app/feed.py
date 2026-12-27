"""GitHub Releases adapter. Fixed asset names, Ed25519 signed envelope, no user tokens."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from packaging.version import Version
import hashlib, json, re, tempfile, os

def channel(version):
    if not re.fullmatch(r'(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}(?:-beta\.[1-9]\d*)?',version):
        raise ValueError('版本号无效')
    return 'beta' if '-beta.' in version else 'stable'

def encode(data):
    return json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()

def request(url):
    r=urlopen(Request(url,headers={'User-Agent':'SVWB-DailyUpdater/1'}),timeout=20)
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

def find_release(cfg,read=read_json):
    repo=cfg['repo']
    tag=latest_tag(cfg,read)
    if tag:
        base='https://github.com/'+repo+'/releases/download/'+tag+'/'
        return verified(cfg,tag,read(base+'update.json')),base

def verified(cfg,tag,envelope):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    m=envelope['release']
    Ed25519PublicKey.from_public_bytes(bytes.fromhex(cfg['public'])).verify(bytes.fromhex(envelope['signature']),encode(m))
    v=m['version']
    if (m['product']!='svwb-daily' or m['repo']!=cfg['repo'] or tag!='v'+v
        or channel(v)!=channel(cfg['version']) or Version(v)<=Version(cfg['version'])):
        raise ValueError('版本或更新通道不匹配')
    name='Update' if m['runtime']==cfg['runtime'] and 'Update' in m else 'Setup'
    item=m[name]
    if not 0<item['size']<2**31 or not re.fullmatch('[0-9a-f]{64}',item['sha256']):
        raise ValueError('更新文件信息无效')
    return dict(**item,version=v,file='SVWB-Daily-'+name+'.exe')

def download(update,cache,get=request,*,progress=None):
    item,base=update
    cache.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=cache) as d:
        tmp=Path(d)/'payload.part'
        size=0
        h=hashlib.sha256()
        with get(base+item['file']) as src,tmp.open('wb') as out:
            while block:=src.read(1024*1024):
                size+=len(block)
                if size>item['size']:raise ValueError('文件过大')
                out.write(block)
                h.update(block)
                if progress:progress(size,item['size'])
        if size!=item['size'] or h.hexdigest()!=item['sha256']:raise ValueError('更新包校验失败')
        final=cache/(item['version']+'-'+item['file'])
        os.replace(tmp,final)
        return final
