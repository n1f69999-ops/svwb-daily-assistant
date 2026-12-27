"""The release control and prompts shared by the workspace and installed builds."""
from PySide6.QtCore import QEvent, QPoint, QRect, QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QDialog, QFrame, QHBoxLayout, QLabel, QPlainTextEdit,
                               QToolButton, QVBoxLayout)
from daily_ui import button, faint, gold, icon, ink, mint, row, symbol, text, warning_text


def routes(window,path,enabled):
    from feed import SOURCES
    box=getattr(window,'update_source',None)
    if box is None:return
    for key,name in SOURCES.items():box.addItem('线路 · '+name if key!='cnb' else '国内镜像 · CNB',key)
    box.model().item(box.findData('cnb')).setEnabled(enabled)
    try:choice=path.read_text('ascii').strip()
    except (OSError,UnicodeError):choice='auto'
    if choice not in SOURCES or (choice=='cnb' and not enabled):choice='auto'
    box.setCurrentIndex(box.findData(choice))
    box.setToolTip('自动选择会比较更新版本和下载速度。手动指定后只使用所选线路。'
                   if enabled else '国内镜像尚未配置，当前使用 GitHub。')
    def save():
        try:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(box.currentData(),'ascii')
        except OSError:
            window.log('提示','无法保存更新线路，仅本次生效')
    box.currentIndexChanged.connect(save)
    box.show()


def selected(window):
    box=getattr(window,'update_source',None)
    return box.currentData() if box is not None else 'auto'


def status(window, label='检查更新', progress=None):
    """Keep the check button's text usable for keyboard and screen readers."""
    btn=window.release_button
    btn.setText(label)
    btn.setAccessibleName(label)
    btn.setEnabled(label=='检查更新')
    if hasattr(window,'update_source'):window.update_source.setEnabled(btn.isEnabled())
    downloading=label=='正在下载…'
    glyph={'等待空闲':'clock-3','即将安装':'circle-check','正在下载…':'download'}.get(label,'refresh-cw')
    if btn.property('releaseGlyph')!=glyph:
        btn.setProperty('releaseGlyph',glyph)
        btn.setIcon(QIcon(icon(glyph,mint if glyph=='circle-check' else gold,16)))
    if hasattr(window,'release_progress'):
        bar=window.release_progress
        bar.setVisible(downloading)
        if downloading:
            bar.setValue(progress or 0)
            window.release_version.setText(f'{progress or 0}%')
        else:
            window.release_version.setText('v'+window.version)
        window.release_version.setVisible(window.release_version.sizeHint().width()<=59)
    hint={'等待空闲':'更新已校验。任务结束并断开游戏后，助手会自动安装并重启。',
          '即将安装':'更新已校验，准备安装并重启。'}.get(label,'')
    if not hint and hasattr(window,'version'):hint='当前版本 v'+window.version
    btn.setToolTip(hint)


class UpdateDialog(QDialog):
    """Window-modal sheet with a dimmed client area. The parent owns the title bar."""
    def __init__(self,window,current,*,version=None,item=None,error=None,downloading=False):
        super().__init__(window,Qt.Dialog|Qt.FramelessWindowHint)
        self.setObjectName('updateDialog')
        self.setWindowModality(Qt.WindowModal)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setSizeGripEnabled(False)
        overlay=QVBoxLayout(self)
        overlay.setContentsMargins(0,0,0,0)
        shade=QFrame()
        shade.setObjectName('updateShade')
        overlay.addWidget(shade)
        center=QVBoxLayout(shade)
        center.setContentsMargins(12,12,12,12)
        self.surface=QFrame()
        self.surface.setObjectName('updateSurface')
        self.surface.setMinimumWidth(424)
        self.surface.setMaximumWidth(456)
        center.addWidget(self.surface,0,Qt.AlignCenter)
        content=QVBoxLayout(self.surface)
        content.setContentsMargins(24,23,24,22)
        content.setSpacing(17)
        if error is not None:
            title='更新包下载失败' if downloading else '无法检查更新'
            note='当前版本可以继续使用。请稍后再试。'
            action,glyph='重试','refresh-cw'
        elif version:
            title='发现新版本'
            if item:
                note='下载完成后将自动校验更新包。\n任务结束且游戏已断开连接时，助手会自动安装并重启。'
                action,glyph='下载更新','download'
            else:
                note='你正在使用工作区版本，本地文件不会被覆盖。\n可以前往发布页下载新版安装包。'
                action,glyph='查看发布页','external-link'
        else:
            title='暂无可用更新'
            note=''
            action,glyph='知道了',''
        self.setWindowTitle(title+' · 影之诗日常助手')
        self.setAccessibleName(title)
        self.setAccessibleDescription(note)
        header=QHBoxLayout()
        header.setSpacing(14)
        if version:
            logo=QLabel()
            logo.setPixmap(window.windowIcon().pixmap(QSize(54,54),self.devicePixelRatioF()))
        else:
            logo=symbol('circle-alert' if error is not None else 'circle-check',
                        warning_text if error is not None else mint,36)
        header.addWidget(logo)
        heading=QVBoxLayout()
        heading.setSpacing(4)
        heading.addWidget(text(title,'updateTitle'))
        if version:
            heading.addLayout(row(text('v'+current,'sub'),symbol('arrow-right',faint,15),
                                  text('v'+version.removeprefix('v'),'newVersion'),None,gap=9))
        else:
            heading.addWidget(text('当前版本  v'+current,'sub'))
        header.addLayout(heading,1)
        close=QToolButton()
        close.setObjectName('updateClose')
        close.setAccessibleName('关闭')
        close.setToolTip('关闭 (Esc)')
        close.setCursor(Qt.PointingHandCursor)
        close.setIcon(QIcon(icon('x',faint,18)))
        close.setIconSize(QSize(18,18))
        close.setFixedSize(30,30)
        close.clicked.connect(self.reject)
        header.addWidget(close,0,Qt.AlignTop)
        content.addLayout(header)
        if item:
            kind='完整安装包' if item.get('file','').endswith('Setup.exe') else '增量更新包'
            info=QFrame()
            info.setObjectName('packageInfo')
            size='%.1f MB'%(item['size']/1e6)
            details=row(symbol('package',faint,17),text(kind,'sub'),None,text(size,'count'),gap=8)
            details.setContentsMargins(14,11,14,11)
            info.setLayout(details)
            content.addWidget(info)
        if note:
            explanation=text(note,'updateNote')
            explanation.setWordWrap(True)
            content.addWidget(explanation)
        actions=QHBoxLayout()
        actions.setSpacing(10)
        if error is not None:
            detail=QPlainTextEdit()
            detail.setObjectName('updateDetails')
            detail.setAccessibleName('错误详情')
            detail.setPlainText(error or '没有返回错误信息。')
            detail.setReadOnly(True)
            detail.setMaximumHeight(100)
            detail.hide()
            content.addWidget(detail)
            def toggle():
                detail.setVisible(detail.isHidden())
                more.setText('查看详情' if detail.isHidden() else '收起详情')
                more.setAccessibleName(more.text())
            more=button('查看详情',toggle,'link')
            more.setAutoDefault(False)
            actions.addWidget(more)
        actions.addStretch()
        if version or error is not None:
            later=button('稍后再说' if version else '关闭',self.reject)
            later.setAutoDefault(False)
            actions.addWidget(later)
        self.primary=button(action,self.accept,'primary',glyph,ink)
        self.primary.setDefault(True)
        actions.addWidget(self.primary)
        content.addLayout(actions)
        window.installEventFilter(self)
        self._align()

    def _align(self):
        parent=self.parentWidget()
        self.setGeometry(QRect(parent.mapToGlobal(QPoint()),parent.size()))

    def eventFilter(self,watched,event):
        if watched is self.parentWidget() and event.type() in (QEvent.Move,QEvent.Resize):
            self._align()
        return super().eventFilter(watched,event)

    def showEvent(self,event):
        super().showEvent(event)
        self._align()
        self.primary.setFocus()


def prompt(window,current,**kwargs):
    dialog=UpdateDialog(window,current,**kwargs)
    try:return dialog.exec()==QDialog.DialogCode.Accepted
    finally:dialog.deleteLater()
