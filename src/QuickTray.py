# -*- coding: UTF-8 -*-
"""
PROJECT_NAME Python_projects
PRODUCT_NAME PyCharm
NAME main
AUTHOR Pfolg
TIME 2025/3/10 10:14
"""
import os.path
import sys

from PySide6.QtCore import QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from Extend.string_data import Data, getLanguage
from Extend.searchbox import SearchBox
from Extend.config_json import read_config_json
from Extend.otherFunc import single_instance
from Extend.tray import Tray

if __name__ == '__main__':
    config_file = Data.config_file
    lines_file = Data.lines_file
    appList_file = Data.appList_file
    if not os.path.exists(Data.user_folder):
        os.mkdir(Data.user_folder)
    # 是否正在测试
    isTest = False
    # 读取配置
    appConfig = read_config_json(config_file)
    # 设定语言
    app_language = getLanguage(appConfig.get("language"))
    # 初始化app
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(appConfig.get("logo")))
    # 初始化托盘
    tray = Tray(
        language=app_language,
        config_file=config_file,
        config=appConfig,
        appList_file=appList_file
    )
    # 搜索框
    searchBox = SearchBox()

    ### 链接动作
    # 搜索框
    tray.action_search.triggered.connect(lambda: searchBox.show())

    # 设置线程
    time1 = QTimer()
    time1.timeout.connect(tray.td_autorun)
    time1.setSingleShot(True)  # 单次触发

    if not isTest:
        time1.start(3000)  # 3s
        # 占用端口以识别单个实例
        lock_socket = single_instance(appConfig.get("port"), tray)
    sys.exit(app.exec())
    # "pyinstaller.exe -F -w -i .\assets\image\luabackend.ico .\QuickTray.py"
