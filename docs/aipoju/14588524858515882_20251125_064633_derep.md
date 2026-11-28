# Google Antigravity登不上？实测有效的登录方法

最近Google Antigravity人气很高，不过不少用户反映登录遇到困难。下面分享我亲测可行的解决思路，希望能帮到同样遇到问题的朋友。

## 先检查账号所属地区

起初我也以为是账号本身出了问题，后来逐一排查才发现，自己的账号并非美国区，这很可能就是登录失败的原因。于是我立刻申请更改了账号地区。

你可以访问这个页面查询账号当前关联的国家或地区：https://policies.google.com/country-association-form

登录后就能直接看到相关信息。

![](img/c1d2a38d3a7c89c2314da107ab92fdc7.png)

## 再确认网络环境

🪜是前提。如果你使用的是公共机场，可能会因为IP地址混乱而导致登录无效。相比之下，自己搭建的VPS通常IP更干净，稳定性也更高，是我个人采用的方案。

## 最后选择合适的代理工具

很多人建议用TUN（虚拟网卡）模式，我曾尝试过“机场+Clash+TUN”的组合，结果依然无法登录。经过多次测试，我更推荐Netch：https://github.com/netchx/netch

这是一款代理工具，比较突出的特点是支持强制代理，并且可以按文件夹维度进行代理设置。

![](img/d25e230be998154766c215c1bd3de945.png)
![](img/504902d144e98ba7ffeedf39fdd9904e.png)
![](img/fde888485f50f95c09328621fbdf3ca4.png)

参照图示，配置一个SOCKS服务，注意第四步需要填入你的VPN或VPS对应端口。

![](img/a728c4de30aa35df5b492c83e904d4c6.png)
![](img/2d23a3005ffa3c479ce916d4306ae9f6.png)
![](img/d31ffe18d9f1079723d472deaac46ff9.png)

接下来设置进程代理，配置完成后点击启动。启动之后，重新打开Google Antigravity，就应该能顺利登录了。

![](img/83e95a189ef983c5c6a49416a68e33b7.png)