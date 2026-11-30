# x_video_downloader_batch
平时用的视频下载网站一次只能下一个视频或gif，甚至有些网站只能下载视频，另一些只能下载gif，所以让grok帮我做了这么个工具。
支持通过浏览器cookie文件下载限制级内容，自由选择清晰度，gif会以mp4格式下载。

由于推特 / X 会经常修改接口名称，所以使用旧版yt-dlp依赖，或者旧发行版的.exe文件，或许会导致工具无法使用，若作者没有及时更新发行版，欢迎各位的Issues。

我会在release中附带详细使用说明，包括如何获取cookie.txt文件，以及使用该文件的风险性，并附带源码，该工具不会收集任何用户使用信息。
这里还是再提醒一下，请大家不要在任何地方传播自己的cookie，以免社交账号被盗。

如果有朋友不知道怎么查自己代理端口的，可以看看自己用的梯子的设置，如果你用的软件很坑爹不给你显示的话，你点击 win + R ，输入powershell 再点击 回车（enter）键，之后弹出一个黑色或蓝色窗口，把下面这句话复制粘贴进去：
Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' | Select-Object ProxyEnable, ProxyServer

然后再点击回车（enter）键执行，执行结果的 ProxyServer 的虚线--------下方显示的http://127.0.0.1:...... 就是你的代理端口了。


The video download websites I usually use can only download one video or GIF at a time, and some websites can only download videos while others can only download GIFs. So I asked Grok to help me create this tool.
Support downloading restricted content through browser cookie files, freely choose clarity, and GIF will be downloaded in MP4 format.
Due to frequent changes in interface names by Twitter/X, using outdated yt-dlp dependencies or outdated distribution. exe files may cause the tool to become unusable. If the author does not update the distribution in a timely manner, please feel free to raise any issues.
I will attach detailed usage instructions in the release, including how to obtain the cookie.txt file, the risks of using the file, and the source code. This tool does not collect any user usage information.
Here is another reminder, please do not spread your cookies anywhere to avoid social media account theft.
If a friend doesn't know how to check their proxy port, they can take a look at the settings of the ladder they are using. If the software you are using is not showing you, click win+R, enter PowerShell, and then click enter. After that, a black or blue window will pop up. Copy and paste the following sentence into it:
Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' | Select-Object ProxyEnable, ProxyServer
Then click the enter key to execute, and the dotted line below the Proxy Server will display the execution result http://127.0.0.1:...... This is your proxy port.
