"""首次使用提示。独立预览仅加载界面部分。"""
import logging
from daily_ui import WindowSheet,button,gold,rule,text,row,symbol
from PySide6.QtCore import Qt,QSize
from PySide6.QtWidgets import QLabel,QVBoxLayout

APP_NAME='影之诗日常助手'
TIPS_SEEN='usage-tips.seen'


class UsageTips(WindowSheet):
    def __init__(self,window):
        super().__init__(window,'firstRunDialog',474,510)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setWindowTitle('使用提示 · '+APP_NAME)
        self.setAccessibleName('使用提示')
        logo=QLabel()
        logo.setPixmap(window.windowIcon().pixmap(QSize(38,38),self.devicePixelRatioF()))
        self.content.addLayout(row(logo,text('开始前，先看这两点','updateTitle'),
                                   None,self.close_button(),gap=13))
        self.content.addWidget(rule())
        first='让游戏留在后台'
        note='开始任务或连战后，游戏会自动转到后台。\n请勿切回或最小化游戏。要接手时，先点「停止运行」。'
        second='把卡牌详情改为「左键点击」'
        route='游戏设置 → 操作 → 鼠标 / 键盘设置 → 对战'
        change='这样鼠标经过卡牌时，详情面板就不会挡住战场。'
        self.setAccessibleDescription(' '.join((first,note,second,route,change)))
        for glyph,heading,body,path in (('monitor',first,note,None),('settings-2',second,change,route)):
            section=QVBoxLayout()
            section.setSpacing(6)
            section.addWidget(text(heading,'heading'))
            if path:
                trail=text(path,'gold')
                trail.setWordWrap(True)
                section.addWidget(trail)
            line=text(body,'updateNote')
            line.setWordWrap(True)
            section.addWidget(line)
            mark=symbol(glyph,gold,21)
            mark.setAlignment(Qt.AlignTop|Qt.AlignHCenter)
            self.content.addLayout(row(mark,section,gap=13))
        self.primary=button('知道了',self.accept,'primary')
        self.primary.setDefault(True)
        self.content.addLayout(row(text('可在「关于与声明」中重新查看','sub'),None,self.primary))


def show_tips(window,*,first_run=False):
    """Remember dismissal per profile, independently of decks, servers and versions."""
    marker=window.base/TIPS_SEEN
    if first_run and marker.is_file():return
    current=getattr(window,'usage_tips',None)
    if current is not None:return current
    dialog=window.usage_tips=UsageTips(window)
    def dismissed(_):
        window.usage_tips=None
        if not first_run:return
        window.skip_next_reminder=True
        try:
            marker.parent.mkdir(parents=True,exist_ok=True)
            marker.touch()
        except OSError:
            logging.exception('未能记录首次使用提示')
            window.log('提示','无法保存提示记录，下次启动会再次显示。')
    dialog.finished.connect(dismissed)
    dialog.open()
    return dialog
