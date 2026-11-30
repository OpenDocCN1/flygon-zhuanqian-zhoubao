# 不会写代码？让 AI 手把手教你做贪吃蛇

有个想法：自己对编程一窍不通，是不是能让 AI 一步步带着做个小游戏？我只负责“复制—粘贴”，剩下的全交给它。

我先下达指令：做一个贪吃蛇游戏，并详细说明在电脑上怎么运行，步骤要拆得很细。我特别说明，编程基础是零。

![](img/659f391d82546aad84d4735cff65e5bd.png)

![](img/f24fa1cbc1009972c1a0d7987a088fb3.png)

AI 给出了大致流程，却没把完整代码交出来。于是我再次提出要求，希望它补全代码。

![](img/8c2ff8c5d3d462abab1e26b0d7cb19a9.png)

拿到代码之后，我又请求它，把具体的操作步骤拆解得更详细一些。

![](img/61004eb79ea961b603f7f421c52daea9.png)

![](img/e5eb789469d8d889edc53bb471cfbd4a.png)

拆解后的步骤看起来相当详细，感觉离成功不远了。可麻烦总是不请自来。我从 Python 官网下载了压缩包，解开后面对一堆陌生文件，完全不知所措：

![](img/9abacf2e93754b55fdb4fe820194acb5.png)

没有办法，只得继续追问 AI：

![](img/13f7731591db900c8d74a83ea7da780d.png)

![](img/84abdc9afe6aae9544b9f99e4a276116.png)

搞清楚了，下载的这个包不需要安装。可紧接着，又冒出一些奇怪的问题……

![](img/06beb8ea7ab1bdd4914d579464b8f32d.png)

![](img/7e8dfd4844caab8b1328fc054cd04119.png)

![](img/0cfd4d09516ee1eeb5abbcb1bf800f6b.png)

原来 AI 也会写出有 Bug 的代码。我把错误信息发过去，请它修复。但它只告诉我改哪里，我不敢自己动手——双击代码文件没反应，大概是漏装了东西。最简单的办法：用记事本新建一个文件。所以我直接让 AI 把修改后的完整代码发给我，免得自己手动改：

![](img/f950113f4050acce29d60b205eb69ab1.png)

游戏终于能运行了，不过速度太快。我又向 AI 提出需求，希望它能加入速度调节功能。

![](img/10dc37740804554ccfa85e3d5d64207a.png)

除此之外，我还试着给游戏添加更多功能。

![](img/7e9f5070341337fdf124891eba34bd38.png)

过程中出了不少报错，我和 AI 反复拉锯。有趣的是，AI 似乎觉得代码太长不爱写，我只好关掉窗口、重新开一个聊天窗口，把需求再发一遍，它才乖乖把全部代码给了出来。

最后，游戏终于跑通了。运行界面如下：

![](img/6c64af3c22f709c1c4b77eec9e47e95b.png)

进入游戏后，先设置速度，再点击开始游戏：

![](img/aff30bfd71063cce4c5f86d613600c42.png)

蛇身吃掉食物之后会变长。

![](img/75cfac2399e9dbcf65d07485a53c1521.png)

一旦蛇头撞到墙壁，就会弹出提示：

![](img/17d90ab5ee17a4f0e5898c844c11d5db.png)

这就是我人生中第一个游戏的完整诞生过程。代码如下（算是开源吧……）

说实话，有点“中二”的小成就感。

import tkinter as tk

import random

class SnakeGame:

def \_\_init\_\_(self):

self.window = tk.Tk()

self.window.title("贪吃蛇游戏")

self.speed = tk.IntVar()

self.speed.set(15) # 默认速度为15

self.create\_speed\_slider()

self.create\_start\_button()

self.canvas = None

self.snake = \[(100, 50), (90, 50), (80, 50)\] # 贪吃蛇初始位置

self.direction = "Right"

self.food = self.create\_food()

self.game\_over = False

self.window.mainloop()

def create\_speed\_slider(self):

speed\_label = tk.Label(self.window, text="请选择速度")

speed\_label.pack()

speed\_slider = tk.Scale(self.window, from\_=1, to=30, orient=tk.HORIZONTAL, variable=self.speed)

speed\_slider.pack()

def create\_start\_button(self):

start\_button = tk.Button(self.window, text="开始游戏", command=self.start\_game)

start\_button.pack()

def start\_game(self):

self.window.destroy()

self.window = tk.Tk()

self.window.title("贪吃蛇游戏")

self.window.bind("<Key>", self.change\_direction)

self.canvas = tk.Canvas(self.window, width=500, height=500)

self.canvas.pack()

self.draw\_snake()

self.draw\_food()

self.move\_snake()

self.window.mainloop()

def create\_food(self):

x = random.randint(1, 49) \* 10

y = random.randint(1, 49) \* 10

return x, y

def draw\_snake(self):

self.canvas.delete(tk.ALL)

for x, y in self.snake:

self.canvas.create\_rectangle(x, y, x+10, y+10, fill="green")

def draw\_food(self):

x, y = self.food

self.canvas.create\_oval(x, y, x+10, y+10, fill="red")

def move\_snake(self):

if not self.game\_over:

head\_x, head\_y = self.snake\[0\]

if self.direction == "Up":

head\_y -= 10

elif self.direction == "Down":

head\_y += 10

elif self.direction == "Left":

head\_x -= 10

elif self.direction == "Right":

head\_x += 10

self.snake.insert(0, (head\_x, head\_y))

if self.check\_collision():

self.game\_over = True

if head\_x == self.food\[0\] and head\_y == self.food\[1\]:

self.food = self.create\_food()

else:

self.snake.pop()

self.draw\_snake()

self.draw\_food()

self.window.after(1000 // self.speed.get(), self.move\_snake)

else:

self.show\_game\_over()

def change\_direction(self, event):

if event.keysym == "Up" and self.direction != "Down":

self.direction = "Up"

elif event.keysym == "Down" and self.direction != "Up":

self.direction = "Down"

elif event.keysym == "Left" and self.direction != "Right":

self.direction = "Left"

elif event.keysym == "Right" and self.direction != "Left":

self.direction = "Right"

def check\_collision(self):

head\_x, head\_y = self.snake\[0\]

if (

head\_x < 0 or head\_x >= 500 or

head\_y < 0 or head\_y >= 500 or

(head\_x, head\_y) in self.snake\[1:\]

):

return True

return False

def show\_game\_over(self):

self.canvas.delete(tk.ALL)

game\_over\_label = tk.Label(self.window, text="你输了")

game\_over\_label.pack()

restart\_button = tk.Button(self.window, text="复活", command=self.restart\_game)

restart\_button.pack()

def restart\_game(self):

self.game\_over = False

self.snake = \[(100, 50), (90, 50), (80, 50)\]

self.direction = "Right"

self.food = self.create\_food()

self.start\_game()

SnakeGame()

顺便提一句，AI 发展迅猛，插件越来越丰富，能实现的功能也越来越多，大家不妨都去试试～

![](img/8e06148b14a569ac0ff5c75e5a88821b.png)

**如果这篇分享对你有帮助，欢迎点个赞~**

**————————**

**我的其他文章链接：**

[1天如何启动一个新的独立站？ChatGPT来助力！](https://articles.zsxq.com/id_x0gdq6cg7inr.html)

[跨境电商的ChatGPT应用指南全集v3.0](https://articles.zsxq.com/id_snow40afo05n.html)

[ChatGPT&AI龙哥盟520杭州线下见面会心得](https://articles.zsxq.com/id_9g3zwtpi8blu.html)