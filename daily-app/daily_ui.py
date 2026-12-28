"""Desktop shell for the daily runner. Keep domain events in daily_desktop."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'work/daily-qt'))
from PySide6.QtCore import Qt, QSize, QRectF, QUrl, QEvent, QPoint, QRect
from PySide6.QtGui import QDesktopServices
from PySide6.QtGui import (QIcon, QPixmap, QPainter, QLinearGradient, QColor,
                           QPainterPath, QPalette)
from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QFrame,
    QVBoxLayout, QHBoxLayout, QStackedLayout, QProgressBar, QSpinBox, QCheckBox,
    QDialog, QSizePolicy,QComboBox,QToolButton)
from PySide6.QtSvg import QSvgRenderer

ICONS = Path(__file__).parent / 'ui-assets'
APP_ICON = ICONS / 'fennie-1A.ico'
APP_ID = 'SVWB.DailyAssistant.'+__import__('distribution').CFG['id']

# Based on the FluentCard layout in PySide6 Fluent UI (ui-assets/Fluent-LICENSE.txt).
class FluentCard(QFrame):
    def __init__(self,padding,spacing):
        super().__init__()
        self.setProperty('fluentRole','card')
        self.content_layout=QVBoxLayout(self)
        self.content_layout.setContentsMargins(padding,padding,padding,padding)
        self.content_layout.setSpacing(spacing)

class Elided(QLabel):
    """Keep a long OCR result or log entry from resizing its whole window."""
    def __init__(self,role=''):
        super().__init__()
        self.setTextFormat(Qt.PlainText)
        self.setObjectName(role)
        self.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Preferred)
        self.full=''

    def put(self,value):
        self.full=value
        self.setAccessibleName(value)
        self.setToolTip(value)
        self.fit()

    def fit(self):
        self.setText(self.fontMetrics().elidedText(self.full,Qt.ElideRight,max(0,self.width()-2)))

    def resizeEvent(self,event):
        super().resizeEvent(event)
        self.fit()

gold, ink, faint, paper, mint = '#f2d094', '#101522', '#adb6cc', '#f2f3fa', '#77dfbd'
panel, line, rail = '#1a2030', '#30374b', '#141a28'
tones = ('#bfa5ff','#83bbff',mint)
warning_text = '#ff9eaa'
PROJECT_URL = 'https://github.com/n1f69999-ops/svwb-daily-assistant'
TERMS_URL = 'https://shadowverse-wb.com/cht/terms/'
decks = [('增幅巫师','101341200','法术、抽牌任务'), ('士兵皇家','101241200','胜场、随从、进化任务')]
left = Qt.AlignLeft | Qt.AlignVCenter
center = Qt.AlignCenter

def style():
    base = """
    QWidget {color:@paper; font:14px "Microsoft YaHei UI";background:transparent}
    QWidget#main,QDialog {background:@ink}
    QFrame#rail {background:@rail;border-right:1px solid @line}
    QFrame[fluentRole="card"] {background:@panel;border:1px solid @line;border-radius:12px}
    QFrame#rule {background:@line}
    QLabel#title {font-size:25px;font-weight:700}
    QLabel#brand {font-size:17px;font-weight:700;color:@gold}
    QLabel#heading {font-size:16px;font-weight:600}
    QLabel#sub {color:@faint;font-size:13px}
    QLabel#small {color:@faint;font-size:12px}
    QLabel#name {font-weight:550;font-size:15px}
    QLabel#gold {font-size:13px;color:@gold}
    QLabel#good {font-size:13px;color:@mint}
    QLabel#risk {color:@warning;font-size:14px;font-weight:600}
    QPushButton#nav:focus,QPushButton#link:focus {border-color:@gold}
    QLabel#deck {font:700 33px "SimSun";color:#fff2d7}
    QLabel#mono {font:14px Consolas;color:@faint}
    QLabel#count {font:600 16px "Segoe UI";color:@paper}
    QLabel#medal {border-radius:20px;background:#292c47}
    QPushButton,QComboBox,QSpinBox {background:#232b3e;border:1px solid #41495e;border-radius:7px;padding:6px 12px;min-height:23px}
    QPushButton:hover,QComboBox:hover,QSpinBox:hover {background:#31394e}
    QPushButton:pressed {background:#121828}
    QPushButton#nav {background:transparent;color:@faint;text-align:left;padding:9px 14px;border-color:transparent}
    QPushButton#nav:hover,QPushButton#link:hover {background:#252c40;color:@paper}
    QPushButton#nav:checked {background:#353039;color:@gold;font-weight:bold;border-color:#514638}
    QPushButton#primary {background:@gold;color:#282031;font-weight:700;padding:8px 20px;border-color:@gold}
    QPushButton#primary:hover {background:#ffe4af}
    QPushButton#primary:pressed {background:#dbb477}
    QPushButton#link {border-color:transparent;background:transparent;color:@faint;font-size:13px;padding:3px 6px}
    QPushButton:disabled,QSpinBox:disabled,QCheckBox:disabled,QComboBox:disabled,QPushButton#primary:disabled {background:#262c3b;color:#959eb4;border-color:#343c52}
    QCheckBox {spacing:10px;padding:4px 0;border:1px solid transparent}
    QCheckBox::indicator {height:17px;width:17px;border-radius:5px;border:1px solid #77819a;background:@ink}
    QCheckBox::indicator:checked {background:@gold;image:url("@check");border-color:@gold}
    QCheckBox::indicator:hover {border-color:@paper}
    QCheckBox::indicator:disabled {border-color:#727c94}
    QPushButton:focus,QSpinBox:focus,QComboBox:focus,QCheckBox:focus,QPushButton#nav:focus,QPushButton#link:focus,QPushButton#primary:focus {border:1px solid #98c9ff}
    QSpinBox {padding-right:25px}
    QSpinBox::up-button,QSpinBox::down-button {width:22px;border:0;background:#333d54}
    QSpinBox::up-button {subcontrol-position:top right;border-top-right-radius:6px}
    QSpinBox::down-button {subcontrol-position:bottom right;border-bottom-right-radius:6px}
    QSpinBox::up-button:hover,QSpinBox::down-button:hover {background:#46536e}
    QSpinBox::up-arrow {image:url("@up");width:14px;height:14px}
    QSpinBox::down-arrow {image:url("@down");width:14px;height:14px}
    QProgressBar {background:#30394f;border:0;border-radius:3px}
    QProgressBar::chunk {border-radius:3px;background:@mint}
    QProgressBar#bar0::chunk {background:#bfa5ff}
    QProgressBar#bar1::chunk {background:#83bbff}
    QScrollArea {border:none;background:transparent}
    QScrollBar:vertical {background:transparent;width:8px}
    QScrollBar::handle:vertical {background:#49546b;border-radius:4px;min-height:26px}
    QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical {height:0}
    QComboBox {combobox-popup:0;padding-right:34px}
    QComboBox::drop-down {subcontrol-origin:padding;subcontrol-position:center right;width:34px;border:0}
    QComboBox::down-arrow {image:url("@down");width:16px;height:16px}
    QComboBox::down-arrow:on {image:url("@up")}
    QComboBox#updateSource {min-height:20px;padding:3px 25px 3px 8px;font-size:13px}
    QComboBox#updateSource::drop-down {width:24px}
    QComboBox QAbstractItemView {background:@panel;color:@paper;selection-background-color:#39445c;
        selection-color:@paper;border:1px solid #49546b;outline:0;padding:3px}
    QComboBox QAbstractItemView::item {min-height:32px;padding:1px 9px;border-radius:4px}
    QComboBox QAbstractItemView::item:selected {background:#39445c;color:@paper}
    QPushButton#release {background:@panel;border:1px solid @line;border-radius:8px;
        padding:7px 9px;text-align:left;color:@paper;font-size:13px}
    QPushButton#release:hover {background:#252c40;border-color:#515d77}
    QPushButton#release:pressed {background:@ink}
    QPushButton#release:disabled {background:@panel;color:@faint}
    QCheckBox#autoUpdate {font-size:13px;color:@faint;spacing:8px;padding:2px 0}
    QCheckBox#autoUpdate:hover {color:@paper}
    QCheckBox#autoUpdate::indicator {width:14px;height:14px;border-radius:4px}
    QProgressBar#releaseProgress,QProgressBar#releaseProgress::chunk {border-radius:1px}
    QProgressBar#releaseProgress::chunk {background:@gold}
    QDialog#updateDialog,QDialog#firstRunDialog {background:transparent}
    QFrame#updateShade {background:rgba(4,7,16,148)}
    QFrame#updateSurface {background:@panel;border:1px solid #424b60;border-radius:16px}
    QLabel#updateTitle {font-weight:700;font-size:21px}
    QLabel#newVersion {font-weight:600;font-size:15px;color:@gold}
    QLabel#updateNote {font-size:14px;color:#cbd3e6}
    QFrame#packageInfo {background:@rail;border-radius:8px}
    QToolButton#updateClose {background:transparent;border:1px solid transparent;border-radius:6px}
    QToolButton#updateClose:hover {background:#30394f}
    QToolButton#updateClose:pressed {background:@ink}
    QToolButton#updateClose:focus,QPushButton#release:focus,QCheckBox#autoUpdate:focus,
    QPlainTextEdit#updateDetails:focus {border:1px solid #98c9ff}
    QPlainTextEdit#updateDetails {background:@rail;color:@faint;border-radius:6px;padding:6px;font-size:13px}
    QFrame#updateSurface QPushButton {min-height:25px;padding:7px 17px}
    QFrame#updateSurface QPushButton#link {padding:6px 3px}
    """
    tokens=dict(paper=paper,rail=rail,gold=gold,ink=ink,panel=panel,line=line,mint=mint,
                faint=faint,warning=warning_text,check=(ICONS/'check.svg').as_posix())
    for direction in ('up','down'):
        tokens[direction]=(ICONS/('chevron-'+direction+'.svg')).as_posix()
    for k,v in tokens.items():
        base = base.replace('@'+k,v)
    return base

def icon(name,color=faint,size=18):
    svg = (ICONS/(name+'.svg')).read_text(encoding='utf-8').replace('currentColor',color)
    pm = QPixmap(size*2,size*2)
    pm.fill(Qt.transparent)
    p=QPainter(pm)
    QSvgRenderer(svg.encode()).render(p)
    p.end()
    pm.setDevicePixelRatio(2)
    return pm

def symbol(name,color=faint,size=18):
    w=QLabel()
    w.setPixmap(icon(name,color,size))
    w.setAlignment(center)
    return w

def text(s,role=''):
    w=QLabel(s)
    w.setObjectName(role)
    w.setTextFormat(Qt.PlainText)
    return w

def button(s,cb,role='',glyph='',color=faint):
    w=QPushButton(('  ' if glyph else '')+s)
    w.setObjectName(role)
    w.setAccessibleName(s)
    w.setCursor(Qt.PointingHandCursor)
    w.clicked.connect(lambda _: cb())
    if glyph:
        w.setIcon(QIcon(icon(glyph,color)))
        w.setIconSize(QSize(18,18))
    return w

def row(*items,gap=10):
    l=QHBoxLayout()
    l.setSpacing(gap)
    for item in items:
        if item is None: l.addStretch()
        elif isinstance(item,QVBoxLayout): l.addLayout(item,1)
        elif isinstance(item,Elided): l.addWidget(item,1)
        else: l.addWidget(item)
    return l

def block(gap=8):
    w=FluentCard(padding=19,spacing=gap)
    return w,w.content_layout

def mode_card(gap):
    card,outer=block(gap)
    pages=QStackedLayout()
    outer.addLayout(pages)
    layouts=[]
    for _ in range(2):
        page=QWidget()
        layout=QVBoxLayout(page)
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(gap)
        pages.addWidget(page)
        layouts.append(layout)
    return card,pages,*layouts

def rule():
    w=QFrame()
    w.setObjectName('rule')
    w.setFixedHeight(1)
    return w

class Banner(QWidget):
    """Draw the existing full card inside a clipped, responsive art slot."""
    def __init__(self,deck,sub):
        super().__init__()
        self.setMinimumHeight(128)
        l=QVBoxLayout(self)
        l.setContentsMargins(26,14,18,14)
        l.setSpacing(5)
        self.name=text('', 'deck')
        self.caption=text(sub,'gold')
        self.note=Elided()
        l.addStretch()
        l.addLayout(row(symbol('sparkles',gold,15),self.caption,None,gap=8))
        l.addWidget(self.name)
        l.addWidget(self.note)
        l.addStretch()
        self.select(deck)

    def select(self,deck):
        name,file,reason=decks[deck]
        self.name.setText(name)
        self.note.put(reason)
        self.art=QPixmap(str(ROOT/'work/follower-art'/(file+'.png')))
        
        self.update()

    def paintEvent(self,event):
        p=QPainter(self)
        p.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        r=QRectF(self.rect())
        path=QPainterPath()
        path.addRoundedRect(r,12,12)
        p.setClipPath(path)
        p.fillRect(r,QColor('#22223c'))
        if self.art.isNull():
            p.end()
            return
        width=min(self.width()*.74,self.height()*4.2)
        height=width*self.art.height()/self.art.width()
        x=self.width()-width
        p.drawPixmap(QRectF(x,(self.height()-height)*.249,width,height),self.art,QRectF(self.art.rect()))
        grad=QLinearGradient(x,0,self.width(),0)
        for t,c in ((0,'#22223c'),(.1,'#ef22223c'),(.34,'#4922223c'),(.62,'#0022223c'),(1,'#7c131b35')):
            grad.setColorAt(t,QColor(c))
        p.fillRect(r,grad)
        p.setPen(QColor('#77d4b389'))
        p.drawRoundedRect(r.adjusted(.5,.5,-.5,-.5),12,12)
        p.end()

class WindowSheet(QDialog):
    """Window-modal sheet over the client area of the owning window."""
    def __init__(self,window,name,minimum=424,maximum=456):
        super().__init__(window,Qt.Dialog|Qt.FramelessWindowHint)
        self.setObjectName(name)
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
        self.surface.setMinimumWidth(minimum)
        self.surface.setMaximumWidth(maximum)
        center.addWidget(self.surface,0,Qt.AlignCenter)
        self.content=QVBoxLayout(self.surface)
        self.content.setContentsMargins(24,23,24,22)
        self.content.setSpacing(17)
        window.installEventFilter(self)
        self._align()

    def close_button(self):
        close=QToolButton()
        close.setObjectName('updateClose')
        close.setAccessibleName('关闭')
        close.setToolTip('关闭 (Esc)')
        close.setCursor(Qt.PointingHandCursor)
        close.setIcon(QIcon(icon('x',faint,18)))
        close.setIconSize(QSize(18,18))
        close.setFixedSize(30,30)
        close.clicked.connect(self.reject)
        return close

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


class Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(self.title)
        self.setWindowIcon(QApplication.windowIcon())
        self.setObjectName('main')
        self.resize(1080,714)
        self.setMinimumSize(940,656)
        outer=QHBoxLayout(self)
        outer.setSpacing(0)
        outer.setContentsMargins(0,0,0,0)
        sidebar=QFrame()
        sidebar.setObjectName('rail')
        sidebar.setFixedWidth(184)
        side=QVBoxLayout(sidebar)
        side.setContentsMargins(14,26,14,20)
        side.setSpacing(7)
        self.brand_icon=QLabel()
        self.brand_icon.setPixmap(self.windowIcon().pixmap(QSize(28,28),self.devicePixelRatioF()))
        side.addLayout(row(self.brand_icon,text('影之诗日常助手','brand'),None,gap=8))
        side.addSpacing(24)
        self.home_btn=button('每日任务',lambda:self.set_mode(False),'nav','list-checks',gold)
        self.series_btn=button('人机连战',lambda:self.set_mode(True),'nav','swords',gold)
        for btn in (self.home_btn,self.series_btn):
            btn.setCheckable(True)
            btn.setAutoExclusive(True)
            side.addWidget(btn)
        self.home_btn.setChecked(True)
        self.decks_btn=button('试用牌组',self.show_decks,'nav','layers')
        self.matches=button('对局记录',lambda:self.show_log(True),'nav','history')
        side.addWidget(self.decks_btn)
        side.addWidget(self.matches)
        side.addStretch()
        self.about_btn=button('关于与声明',self.show_about,'nav','circle-help')
        side.addWidget(self.about_btn)
        self.connection=button('设备管理',self.devices,'nav','monitor')
        side.addWidget(self.connection)
        side.addWidget(rule())
        self.device_label=Elided('sub')
        self.state_label=text('','good')
        side.addSpacing(4)
        side.addLayout(row(symbol('plug',mint,16),self.device_label))
        side.addWidget(self.state_label)
        side.addSpacing(6)
        self.release_button=button('检查更新',lambda:None,'release')
        self.release_button.setIcon(QIcon(icon('refresh-cw',gold,16)))
        self.release_button.setIconSize(QSize(16,16))
        meta=QVBoxLayout(self.release_button)
        meta.setContentsMargins(9,3,10,3)
        meta.setSpacing(0)
        self.release_version=text('v'+self.version,'small')
        self.release_version.setAttribute(Qt.WA_TransparentForMouseEvents)
        meta.addWidget(self.release_version,1,Qt.AlignRight|Qt.AlignVCenter)
        self.release_progress=QProgressBar()
        self.release_progress.setObjectName('releaseProgress')
        self.release_progress.setAccessibleName('更新包下载进度')
        self.release_progress.setTextVisible(False)
        self.release_progress.setFixedHeight(3)
        self.release_progress.hide()
        meta.addWidget(self.release_progress)
        if self.release_version.sizeHint().width()>59:
            self.release_version.hide()
            self.release_button.setToolTip('当前版本 v'+self.version)
        side.addWidget(self.release_button)
        self.update_source=QComboBox()
        self.update_source.setObjectName('updateSource')
        self.update_source.setAccessibleName('更新线路')
        self.update_source.hide()
        side.addWidget(self.update_source)
        self.auto_update=QCheckBox('自动更新')
        self.auto_update.setObjectName('autoUpdate')
        self.auto_update.hide()
        side.addWidget(self.auto_update)
        outer.addWidget(sidebar)
        main=QVBoxLayout()
        main.setContentsMargins(24,18,24,18)
        main.setSpacing(14)
        outer.addLayout(main,1)
        self.action=button('一键清日常',self.action_clicked,'primary','play',ink)
        self.action.setMinimumWidth(144)
        self.read=button('只读任务',self.read_tasks,'','scan-line')
        self.status=text('','good')
        self.status.setMinimumWidth(60)
        self.today=text('','sub')
        self.page_title=text('每日任务','title')
        main.addLayout(row(self.page_title,self.status,None,self.today,self.read,self.action,gap=14))
        self.banner=Banner(0,'试用牌组   /   自动选择')
        main.addWidget(self.banner)
        mid=QHBoxLayout()
        mid.setSpacing(14)
        taskbox,self.progress_pages,l,series=mode_card(5)
        series.addLayout(row(text('选择试用牌组','heading'),None,text('全程使用同一套牌','sub')))
        series.addStretch()
        picks=QHBoxLayout()
        picks.setSpacing(12)
        self.deck_buttons={}
        for key,name,glyph in [('royal','士兵皇家','swords'),('boost','增幅巫师','wand-sparkles')]:
            btn=button(name,lambda:self.reset_series(),'nav',glyph,gold)
            btn.setCheckable(True)
            btn.setAutoExclusive(True)
            btn.setMinimumHeight(46)
            picks.addWidget(btn,1)
            self.deck_buttons[key]=btn
        series.addLayout(picks)
        self.deck_buttons['royal'].setChecked(True)
        series.addStretch()
        series.addWidget(rule())
        series.addStretch()
        self.series_count=text('','count')
        self.series_result=text('','good')
        series.addLayout(row(text('本次战绩','heading'),None,self.series_count))
        self.series_bar=QProgressBar()
        self.series_bar.setObjectName('bar0')
        self.series_bar.setAccessibleName('连战完成局数')
        self.series_bar.setTextVisible(False)
        self.series_bar.setFixedHeight(6)
        series.addSpacing(6)
        series.addWidget(self.series_bar)
        series.addSpacing(4)
        series.addLayout(row(self.series_result,None,text('按 Esc 停止','sub')))
        self.summary=text('','sub')
        l.addLayout(row(text('任务进度','heading'),None,self.summary))
        self.bars=[]
        for j in range(3):
            if j:l.addWidget(rule())
            medal=symbol('scroll-text',tones[j],20)
            medal.setObjectName('medal')
            medal.setFixedSize(40,40)
            col=QVBoxLayout()
            col.setSpacing(9)
            col.addStretch()
            val=text('','count')
            title=Elided('name')
            col.addLayout(row(title,val))
            bar=QProgressBar()
            bar.setObjectName('bar'+str(j))
            
            bar.setTextVisible(False)
            bar.setFixedHeight(6)
            bar.setRange(0,1)
            col.addWidget(bar)
            col.addStretch()
            result=text('','sub')
            result.setMinimumWidth(47)
            result.setAlignment(Qt.AlignRight|Qt.AlignVCenter)
            l.addLayout(row(medal,col,result,gap=15),1)
            self.bars.append((medal,title,val,bar,result))
        taskbox.setMinimumHeight(238)
        mid.addWidget(taskbox,2)
        config,self.option_pages,c,options=mode_card(7)
        config.setMinimumWidth(262)
        options.addLayout(row(text('连战设置','heading'),None,symbol('settings-2',gold)))
        self.series_limit=QSpinBox()
        self.series_limit.setRange(1,99)
        self.series_limit.setValue(5)
        self.series_limit.setAccessibleName('连战局数')
        self.series_limit.setMinimumWidth(80)
        self.series_limit.valueChanged.connect(self.reset_series)
        options.addLayout(row(text('连战局数'),None,self.series_limit))
        self.unlimited=QCheckBox('不限局数，手动停止')
        self.unlimited.setCursor(Qt.PointingHandCursor)
        self.unlimited.toggled.connect(self.reset_series)
        options.addWidget(self.unlimited)
        options.addWidget(rule())
        options.addLayout(row(text('练习对手','sub'),None,text('初级精灵')))
        self.series_hint=text('正常进攻，不读取或刷新每日任务','small')
        options.addWidget(self.series_hint)
        c.addLayout(row(text('运行设置','heading'),None,symbol('settings-2',gold)))
        self.refresh=QCheckBox('自动刷新随机及阶位任务')
        self.refresh.setChecked(True)
        self.refresh.setCursor(Qt.PointingHandCursor)
        self.refresh_info=text('等待读取','sub')
        c.addWidget(self.refresh_info)
        c.addWidget(self.refresh)
        c.addWidget(text('每天最多一次，刷新可能降低奖励','small'))
        c.addWidget(rule())
        self.limit=QSpinBox()
        self.limit.setRange(1,99)
        self.limit.setValue(30)
        self.limit.setAccessibleName('本次局数上限')
        self.limit.setMinimumWidth(80)
        c.addLayout(row(text('本次局数上限'),None,self.limit))
        c.addWidget(rule())
        c.addLayout(row(text('练习对手','sub'),None,text('初级精灵')))
        mid.addWidget(config,1)
        main.addLayout(mid,3)
        logs,box=block(2)
        box.setContentsMargins(19,10,16,12)
        self.full=button('全部记录',lambda:self.show_log(False),'link','expand')
        self.folder=button('打开记录目录',self.open_folder,'link','folder-open')
        self.feedback_btn=button('导出反馈',self.show_feedback,'link','scroll-text',gold)
        box.addLayout(row(symbol('terminal',gold),text('运行日志','heading'),None,self.feedback_btn,self.folder,self.full))
        self.logs=[]
        for _ in range(4):
            cells=[text('','mono'),text('','gold'),Elided()]
            self.logs.append(cells)
            box.addLayout(row(*cells,gap=18),1)
        logs.setMinimumHeight(154)
        main.addWidget(logs,2)
        self.setTabOrder(self.action,self.read)

    def keyPressEvent(self,event):
        if event.key()==Qt.Key_Escape:
            self.halt()
            event.accept()
        else:
            super().keyPressEvent(event)

    def dialog(self,title,width=520):
        d=QDialog(self)
        d.setWindowTitle(title+' · 影之诗日常助手')
        d.setMinimumWidth(width)
        layout=QVBoxLayout(d)
        layout.setContentsMargins(22,22,22,22)
        layout.setSpacing(14)
        layout.addWidget(text(title,'heading'))
        d.setAttribute(Qt.WA_DeleteOnClose)
        return d,layout

    def show_about(self):
        d,l=self.dialog('关于与声明',540)
        d.setObjectName('aboutDialog')
        d.setMaximumWidth(620)
        def review_tips():
            from daily_notice import show_tips
            d.accept()
            show_tips(self)
        tips=button('使用提示',review_tips,'link','book-open')
        tips.setAutoDefault(False)
        l.addLayout(row(text('影之诗日常助手','name'),text('v'+self.version,'gold'),None,tips))
        card,body=block(8)
        body.addWidget(text('免责声明','heading'))
        for i,(title,detail) in enumerate((
            ('本软件免费','如果你为本软件付了费，请向收费方申请退款。'),
            ('供个人学习与交流','用于学习 Python 编程、计算机视觉和 UI 自动化。请勿冒充官方收费。'),
            ('使用本软件可能导致游戏账号被封禁','人机模式也有风险。请先阅读所在区服的游戏协议。'),
        )):
            if i:body.addWidget(rule())
            body.addWidget(text(title,'risk'))
            line_text=text(detail)
            line_text.setWordWrap(True)
            body.addWidget(line_text)
        l.addWidget(card)
        note=text('本项目与游戏运营方无隶属或授权关系。角色、卡图和界面素材的权利归各自权利人所有。若涉及侵权，请通过项目页面联系维护者核实移除。','sub')
        note.setWordWrap(True)
        l.addWidget(note)
        def open_page(url):
            if not QDesktopServices.openUrl(QUrl(url)):
                note.setText('打开失败，请复制链接到浏览器查看。\n'+url)
                note.setTextInteractionFlags(Qt.TextSelectableByMouse|Qt.TextSelectableByKeyboard)
        close=button('关闭',d.accept,'primary')
        close.setDefault(True)
        l.addLayout(row(button('国际服协议',lambda:open_page(TERMS_URL),'link'),
                        button('引用与致谢',lambda:open_page(PROJECT_URL+'/blob/main/CREDITS.md'),'link'),
                        button('联系维护者',lambda:open_page(PROJECT_URL+'/issues'),'link'),None,close))
        d.open()
        close.setFocus()

    def show_decks(self):
        d,l=self.dialog('试用牌组',620)
        for j in range(2):
            banner=Banner(j,'自动选择规则')
            l.addWidget(banner)
        l.addWidget(text('同时存在多种任务时，优先完成法术和抽牌任务。','sub'))
        d.open()

def make_app():
    if sys.platform=='win32':
        # Group the running Qt window separately from other pythonw applications.
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
    app=QApplication(sys.argv)
    brand=QIcon(str(APP_ICON))
    app.setWindowIcon(brand if not brand.pixmap(32,32).isNull() else QIcon(icon('gallery-vertical-end',gold,24)))
    if app.platformName()=='offscreen':
        from PySide6.QtGui import QFontDatabase
        import os
        for filename in ['msyh.ttc','msyhbd.ttc','simsun.ttc','consola.ttf','segoeui.ttf','seguisb.ttf']:
            QFontDatabase.addApplicationFont(str(Path(os.environ['WINDIR'])/'Fonts'/filename))
    app.setStyle('Fusion')
    pal=app.palette()
    for role,color in ((QPalette.Window,ink),(QPalette.Base,panel),(QPalette.Text,paper),
                       (QPalette.ButtonText,paper),(QPalette.Button,rail),(QPalette.Highlight,gold),
                       (QPalette.HighlightedText,ink)):
        pal.setColor(role,QColor(color))
    app.setPalette(pal)
    app.setStyleSheet(style())
    return app
