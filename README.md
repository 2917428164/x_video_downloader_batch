<img width="622" height="592" alt="image" src="https://github.com/user-attachments/assets/14a7fefc-5ca9-4bdb-a447-b97f9803dfde" /># x_video_downloader_batch-
平时用的视频下载网站一次只能下一个视频或gif，甚至有些网站只能下载视频，另一些只能下载gif，所以让grok帮我做了这么个工具。
支持通过浏览器cookie文件下载限制级内容，自由选择清晰度，gif会以mp4格式下载。

我会在release中附带详细使用说明，包括如何获取cookie.txt文件，以及使用该文件的风险性，并附带源码，该工具不会收集任何用户使用信息。
这里还是再提醒一下，请大家不要在任何地方传播自己的cookie，以免社交账号被盗。

如果有朋友不知道怎么查自己代理端口的，可以看看自己用的梯子的设置，如果你用的软件很坑爹不给你显示的话，你点击 win + R ，输入powershell 再点击 回车（enter）键，之后弹出一个黑色或蓝色窗口，把下面这句话复制粘贴进去：
Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' | Select-Object ProxyEnable, ProxyServer

然后再点击回车（enter）键执行，执行结果的 ProxyServer 的虚线--------下方显示的http://127.0.0.1:...... 就是你的代理端口了。
