"""Only imported by the installed edition. Keep working copy and test channels separate."""
from pathlib import Path
import os,sys,json,ctypes,subprocess,threading,queue,hashlib
from feed import find_release,download,channel
ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/'release.json').read_text('utf8'))
VERSION=CFG['version']
DATA=Path(os.environ['LOCALAPPDATA'])/'SVWB-Daily'/CFG['id']/'data'
DATA.mkdir(parents=True,exist_ok=True)
pending=None
mutex=None

def start():
    global mutex
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.CreateMutexW.restype=ctypes.c_void_p
    mutex=k.CreateMutexW(None,False,'SVWB-Daily-'+CFG['id'])
    if not mutex or ctypes.get_last_error()==183:
        ctypes.windll.user32.MessageBoxW(None,'这个版本的助手已经打开，请先关闭旧窗口。','影之诗日常助手',48)
        return False
    return True

def finish(code):
    if pending and not code:
        file,item=pending
        with file.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=item['sha256']:raise ValueError('更新文件已变化')
        # The installer checks AppMutex again before making any changes.
        ctypes.windll.kernel32.CloseHandle(ctypes.c_void_p(mutex))
        subprocess.Popen(install_command(file),cwd=file.parent)
    return code

def install_command(file):
    return [str(file),'/DIR='+str(ROOT),'/SVWBUPDATE=1','/SVWBAUTO=1',
            '/SP-','/SILENT','/NORESTART']

def attach(window):
    from PySide6.QtCore import QTimer
    from PySide6.QtWidgets import QApplication
    import daily_updates as ui
    import logging
    btn=window.release_button
    auto=window.auto_update
    disabled=DATA.parent/'auto-update.off'
    auto.setChecked(bool(CFG['repo']) and CFG['id']=='stable' and not disabled.exists())
    auto.setVisible(bool(CFG['repo']))
    auto.setToolTip('启动时和每小时检查更新。下载并验证后，等任务结束、设备断开再安装并重启。')
    jobs=queue.SimpleQueue()
    ready=None
    running=False
    percent=0
    transfer=None
    ui.routes(window,DATA.parent/'source.txt',bool(CFG.get('cnb')) and CFG['id']=='stable')
    ui.status(window)

    def idle():
        return (not window.busy and not window.closing and not window.em.serial
                and not getattr(window,'cleaning',False) and not QApplication.activeModalWidget()
                and not QApplication.activePopupWidget())

    def reset():
        ui.status(window)

    def confirm(**kwargs):
        nonlocal running
        # An automatic check may fire in the modal event loop.
        running=True
        try:return ui.prompt(window,VERSION,**kwargs)
        finally:running=False

    def changed(enabled):
        nonlocal ready
        try:
            if enabled:disabled.unlink(missing_ok=True)
            else:disabled.touch()
        except OSError:
            logging.exception('自动更新偏好保存失败')
            window.log('提示','无法保存自动更新设置，仅对本次启动有效')
        if not enabled and ready and not ready[2]:
            ready=None
            reset()
        if enabled:check(False)

    def submit(fn,manual,kind):
        nonlocal running,percent,transfer
        running=True
        percent=0
        transfer=kind
        ui.status(window,'正在检查…' if kind=='check' else '正在下载…')
        def work():
            try:jobs.put((manual,kind,fn(),None))
            except Exception as e:
                logging.exception('更新检查或下载失败')
                jobs.put((manual,kind,None,str(e) or type(e).__name__))
        threading.Thread(target=work,daemon=True).start()

    def progress(done,total):
        nonlocal percent
        percent=min(99,done*100//total)

    def fetch(release,manual):
        item,_=release
        window.log('提示','正在下载 '+item['version'])
        submit(lambda:(download(release,DATA.parent/'updates',progress=progress,
                    route=lambda key:jobs.put((manual,'route',key,None))),item),manual,'download')

    def check(manual=True):
        if running or ready or window.closing or not CFG['repo']:return
        if not manual and not auto.isChecked():return
        source=ui.selected(window)
        submit(lambda:find_release(CFG,source=source),manual,'check')

    def poll():
        nonlocal running,ready
        global pending
        if window.closing:return
        if ready:
            if not idle():return
            file,item,manual=ready
            if not manual and not auto.isChecked():
                ready=None
                reset()
                return
            pending=(file,item)
            if not window.close():pending=None
            else:timer.stop()
            return
        if jobs.empty():
            if running and transfer=='download':ui.status(window,'正在下载…',percent)
            return
        manual,kind,result,error=jobs.get()
        if kind=='route':
            window.log('更新','下载线路 · '+('国内镜像 CNB' if result=='cnb' else 'GitHub'))
            return
        running=False
        reset()
        if not manual and not auto.isChecked():return
        if error is not None:
            window.log('提示','更新失败，已保留当前版本。'+error[:120])
            if manual and confirm(error=error,downloading=kind=='download'):check(True)
            return
        if kind=='check':
            if not result:
                if manual:confirm()
                return
            item,base=result
            if manual and not confirm(version=item['version'],item=item):return
            fetch(result,manual)
            return
        file,item=result
        ready=(file,item,manual)
        ui.status(window,'即将安装' if idle() else '等待空闲')
        window.log('提示',item['version']+' 已校验，任务结束且设备断开后自动安装并重启。')

    btn.clicked.connect(lambda:check(True))
    auto.toggled.connect(changed)
    timer=QTimer(window)
    timer.timeout.connect(poll)
    timer.start(500)
    interval=QTimer(window)
    interval.timeout.connect(lambda:check(False))
    interval.start(3600000)
    initial=QTimer(window)
    initial.setSingleShot(True)
    initial.timeout.connect(lambda:check(False))
    initial.start(5000)
