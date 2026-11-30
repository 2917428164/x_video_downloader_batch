#推特视频批量下载工具

import yt_dlp
import sys
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
    QFileDialog,
    QMessageBox,
)
from PySide6.QtCore import (
    QThread,
    Signal,
)
from PySide6.QtGui import QIcon
import os
import re
import ctypes



def resource_path(relative_path: str) -> str:
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, relative_path)


class DownloadWorker(QThread):
    log_signal = Signal(str)
    finished_signal = Signal(int, int, list)  # 成功数, 失败数, 失败链接

    def __init__(self, urls: list[str], ydl_opts: dict):
        super().__init__()
        self.urls = urls
        self.ydl_opts = ydl_opts
        self._stop = False

    def stop(self):
        self._stop = True

    def friendly_error(self, raw: str) -> str:
        text = re.sub(r"\x1b\[[0-9;]*m", "", raw)
        if "Could not copy Chrome cookie database" in text:
            return "无法读取浏览器 Cookie（文件被锁定）。请完全退出浏览器，或改用 cookies.txt。"
        if "Failed to decrypt with DPAPI" in text:
            return "无法解密浏览器 Cookie。Windows 上的 Edge/Chrome 有这个限制，请改用 cookies.txt，或换 Firefox。"
        if "No video could be found in this tweet" in text:
            return "没有找到视频。可能是推文里没有视频，或内容受限制，需要有效的登录 Cookie。"
        if "Video #" in text and "unavailable" in text:
            return "视频不可用。可能是敏感内容且当前没有有效登录态，或视频已被限制。"
        return text.strip()

    def run(self):
        success, failed = 0, 0
        failed_urls = []
        total = len(self.urls)

        def progress_hook(d):
            if d["status"] == "finished":
                filename = os.path.basename(d.get("filename", ""))
                self.log_signal.emit(f"  下载完成: {filename}")

        opts = dict(self.ydl_opts)
        opts["progress_hooks"] = [progress_hook]
        opts["quiet"] = True
        opts["no_warnings"] = True

        with yt_dlp.YoutubeDL(opts) as ydl:
            for i, url in enumerate(self.urls, start=1):
                if self._stop:
                    self.log_signal.emit("已停止，剩余链接未下载。")
                    break
                self.log_signal.emit(f"[{i}/{total}] 开始下载: {url}")
                try:
                    ydl.download([url])
                    success += 1
                except Exception as e:
                    failed += 1
                    failed_urls.append(url)
                    self.log_signal.emit(f"  失败: {self.friendly_error(str(e))}")

        self.finished_signal.emit(success, failed, failed_urls)


class XDownloader(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("X 视频批量下载器")
        self.resize(620, 560)
        icon = QIcon(resource_path("asset/knt_hd.ico"))
        self.setWindowIcon(icon)

        # 1. 多行链接输入框
        self.url_input = QPlainTextEdit()
        self.url_input.setPlaceholderText("每行粘贴一条推文链接...")

        # 2. 清晰度与浏览器 Cookie 下拉框
        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["最高画质", "1080p", "720p", "480p"])

        self.cookie_combo = QComboBox()
        self.cookie_combo.addItems(["不使用", "chrome", "edge", "firefox"])

        # 3. 代理地址
        self.proxy_input = QLineEdit()
        self.proxy_input.setPlaceholderText("可选，例如 http://127.0.0.1:7890")

        # 4. 保存目录
        self.dir_input = QLineEdit("./videos")
        self.dir_btn = QPushButton("选择目录")
        self.dir_btn.clicked.connect(self.choose_save_dir)

        # 5. 开始按钮与日志输出框
        self.start_btn = QPushButton("开始批量下载")
        self.start_btn.clicked.connect(self.on_start_clicked)
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)

        self.worker = None

        self.cookie_file_input = QLineEdit()
        self.cookie_file_input.setPlaceholderText("可选，比直接读取浏览器更稳定")
        self.cookie_file_btn = QPushButton("选择 cookies.txt")
        self.cookie_file_btn.clicked.connect(self.choose_cookie_file)

        self.stop_btn = QPushButton("停止下载")
        self.stop_btn.setEnabled(False)
        self.stop_btn.clicked.connect(self.on_stop_clicked)

        # 布局
        row_opts = QHBoxLayout()
        row_opts.addWidget(QLabel("清晰度:"))
        row_opts.addWidget(self.quality_combo)
        row_opts.addWidget(QLabel("浏览器 Cookie:"))
        row_opts.addWidget(self.cookie_combo)

        row_proxy = QHBoxLayout()
        row_proxy.addWidget(QLabel("代理地址:"))
        row_proxy.addWidget(self.proxy_input)

        row_dir = QHBoxLayout()
        row_dir.addWidget(QLabel("保存目录:"))
        row_dir.addWidget(self.dir_input)
        row_dir.addWidget(self.dir_btn)

        row_cookie_file = QHBoxLayout()
        row_cookie_file.addWidget(QLabel("Cookie 文件:"))
        row_cookie_file.addWidget(self.cookie_file_input)
        row_cookie_file.addWidget(self.cookie_file_btn)

        row_btns = QHBoxLayout()
        row_btns.addWidget(self.start_btn)
        row_btns.addWidget(self.stop_btn)



        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("推文链接（一行一个）:"))
        layout.addWidget(self.url_input)
        layout.addLayout(row_opts)
        layout.addLayout(row_proxy)
        layout.addLayout(row_dir)
        layout.addLayout(row_cookie_file)
        layout.addLayout(row_btns)
        layout.addWidget(QLabel("下载日志:"))
        layout.addWidget(self.log_output)

    def choose_save_dir(self,checked = False):
        directory = QFileDialog.getExistingDirectory(self , caption="选择视频保存文件夹" , 
                                                     dir="" , options=QFileDialog.Option.ShowDirsOnly)
        if directory:
            # 这里拿到的才是用户选择的路径
            self.save_dir = directory
            self.dir_input.setText(directory)
        else:
            self.dir_input.setText("用户取消了选择")

    def choose_cookie_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            caption="选择 cookies.txt",
            dir="",
            filter="Cookie 文件 (*.txt);;所有文件 (*.*)",
        )
        if path:
            self.cookie_file_input.setText(path)

    def normalize_url(self, url: str) -> str:
        url = url.split("?")[0]
        return re.sub(r"/(video|photo)/\d+$", "", url)

    def build_ydl_opts(self, save_dir: str) -> dict:
        quality_map = {
            "最高画质": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "1080p": "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best",
            "720p": "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best",
            "480p": "bestvideo[height<=480][ext=mp4]+bestaudio[ext=m4a]/best[height<=480][ext=mp4]/best",
        }
        opts = {
            "format": quality_map[self.quality_combo.currentText()],
            "outtmpl": os.path.join(save_dir, "%(uploader)s_%(id)s.%(ext)s"),
            "noplaylist": True,
        }
        proxy = self.proxy_input.text().strip()
        if proxy:
            opts["proxy"] = proxy
        cookie_file = self.cookie_file_input.text().strip()
        if cookie_file:
            opts["cookiefile"] = cookie_file
        else:
            browser = self.cookie_combo.currentText()
            if browser != "不使用":
                opts["cookiesfrombrowser"] = (browser,)
        return opts
    def on_start_clicked(self):
        raw_lines = self.url_input.toPlainText().splitlines()
        urls = [self.normalize_url(line.strip()) for line in raw_lines if line.strip()]
        if not urls:
            QMessageBox.warning(self, "提示", "请先粘贴至少一条推文链接")
            return
        save_dir = self.dir_input.text().strip()
        if not save_dir:
            QMessageBox.warning(self, "提示", "请先选择保存目录")
            return
        os.makedirs(save_dir, exist_ok=True)
        cookie_file = self.cookie_file_input.text().strip()
        if cookie_file and not os.path.isfile(cookie_file):
            QMessageBox.warning(self, "提示", "找不到这个 cookies.txt 文件，请重新选择")
            return
        opts = self.build_ydl_opts(save_dir)
        self.log_output.clear()
        self.log_output.append(f"准备下载 {len(urls)} 条链接...")
        if cookie_file:
            self.log_output.append(f"Cookie 来源: 文件 {cookie_file}")
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.worker = DownloadWorker(urls, opts)
        self.worker.log_signal.connect(self.log_output.append)
        self.worker.finished_signal.connect(self.on_download_finished)
        self.worker.start()
    def on_stop_clicked(self):
        if self.worker is not None:
            self.worker.stop()
            self.stop_btn.setEnabled(False)
            self.log_output.append("正在停止，当前这条结束后就会停下...")
    def on_download_finished(self, success: int, failed: int, failed_urls: list):
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.log_output.append(f"\n全部完成！成功 {success} 条，失败 {failed} 条。")
        if failed_urls:
            self.log_output.append("失败链接：")
            for url in failed_urls:
                self.log_output.append(f"  {url}")
        QMessageBox.information(self, "下载完成", f"成功 {success} 条，失败 {failed} 条")


if __name__ == "__main__":
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("qs.x_downloader.1.0")
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(resource_path("asset/knt_hd.ico")))
    win = XDownloader()
    win.show()
    sys.exit(app.exec())


