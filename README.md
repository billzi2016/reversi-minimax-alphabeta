# reversi-minimax-alphabeta

<!-- 本文件用中文说明项目用途、运行方式和输出结构。 -->

使用 Python + pygame 自动生成一盘黑白棋（Reversi/Othello）对局。双方都由 minimax 决策，并使用 alpha-beta 剪枝加速搜索。默认搜索深度为 10。

程序不会弹出游戏窗口，会直接把每一步棋盘保存成 jpg 图片：

```text
games/
  001/
    001.jpg
    002.jpg
    003.jpg
    ...
```

再次运行会自动创建下一局目录，例如 `games/002`、`games/003`。

## 安装依赖

```bash
pip install pygame
```

## 运行

```bash
python main.py
```

默认参数：

- 搜索深度：`6`
- 图片尺寸：`900x900`
- 保存目录：`games`
- 生成盘数：`1`

也可以手动指定：

```bash
python main.py --depth 10 --size 900 --games-dir games
```

一次生成三盘：

```bash
python main.py --games 3
```

这会连续生成三局，不展示棋盘窗口，只写入图片文件。目录会自动递增，例如已有 `games/001` 时，新运行会从 `games/002` 开始继续保存。

运行完成后，终端会输出保存了多少张图片，以及最终比分。

## 实现说明

`main.py` 中包含中文注释。AI 决策使用 minimax，并在搜索过程中做 alpha-beta 剪枝；同时加入局面缓存（置换表），避免同一盘棋搜索时重复计算已经评估过的局面。

## 添加图片到 README

生成对局图片后，可以运行：

```bash
python add_image_to_readme.py
```

脚本会动态读取 `games` 里的前三个对局目录，并把图片写入下面的自动生成区域。

<!-- GAMES_IMAGES_START -->

## 三次 Test

### Test 1

![Game 001 Frame 001](games/001/001.jpg)

![Game 001 Frame 002](games/001/002.jpg)

![Game 001 Frame 003](games/001/003.jpg)

![Game 001 Frame 004](games/001/004.jpg)

![Game 001 Frame 005](games/001/005.jpg)

![Game 001 Frame 006](games/001/006.jpg)

![Game 001 Frame 007](games/001/007.jpg)

![Game 001 Frame 008](games/001/008.jpg)

![Game 001 Frame 009](games/001/009.jpg)

![Game 001 Frame 010](games/001/010.jpg)

![Game 001 Frame 011](games/001/011.jpg)

![Game 001 Frame 012](games/001/012.jpg)

![Game 001 Frame 013](games/001/013.jpg)

![Game 001 Frame 014](games/001/014.jpg)

![Game 001 Frame 015](games/001/015.jpg)

![Game 001 Frame 016](games/001/016.jpg)

![Game 001 Frame 017](games/001/017.jpg)

![Game 001 Frame 018](games/001/018.jpg)

![Game 001 Frame 019](games/001/019.jpg)

![Game 001 Frame 020](games/001/020.jpg)

![Game 001 Frame 021](games/001/021.jpg)

![Game 001 Frame 022](games/001/022.jpg)

![Game 001 Frame 023](games/001/023.jpg)

![Game 001 Frame 024](games/001/024.jpg)

![Game 001 Frame 025](games/001/025.jpg)

![Game 001 Frame 026](games/001/026.jpg)

![Game 001 Frame 027](games/001/027.jpg)

![Game 001 Frame 028](games/001/028.jpg)

![Game 001 Frame 029](games/001/029.jpg)

![Game 001 Frame 030](games/001/030.jpg)

![Game 001 Frame 031](games/001/031.jpg)

![Game 001 Frame 032](games/001/032.jpg)

![Game 001 Frame 033](games/001/033.jpg)

![Game 001 Frame 034](games/001/034.jpg)

![Game 001 Frame 035](games/001/035.jpg)

![Game 001 Frame 036](games/001/036.jpg)

![Game 001 Frame 037](games/001/037.jpg)

![Game 001 Frame 038](games/001/038.jpg)

![Game 001 Frame 039](games/001/039.jpg)

![Game 001 Frame 040](games/001/040.jpg)

![Game 001 Frame 041](games/001/041.jpg)

![Game 001 Frame 042](games/001/042.jpg)

![Game 001 Frame 043](games/001/043.jpg)

![Game 001 Frame 044](games/001/044.jpg)

![Game 001 Frame 045](games/001/045.jpg)

![Game 001 Frame 046](games/001/046.jpg)

![Game 001 Frame 047](games/001/047.jpg)

![Game 001 Frame 048](games/001/048.jpg)

![Game 001 Frame 049](games/001/049.jpg)

![Game 001 Frame 050](games/001/050.jpg)

![Game 001 Frame 051](games/001/051.jpg)

![Game 001 Frame 052](games/001/052.jpg)

![Game 001 Frame 053](games/001/053.jpg)

![Game 001 Frame 054](games/001/054.jpg)

![Game 001 Frame 055](games/001/055.jpg)

![Game 001 Frame 056](games/001/056.jpg)

![Game 001 Frame 057](games/001/057.jpg)

![Game 001 Frame 058](games/001/058.jpg)

![Game 001 Frame 059](games/001/059.jpg)

![Game 001 Frame 060](games/001/060.jpg)

![Game 001 Frame 061](games/001/061.jpg)

### Test 2

![Game 002 Frame 001](games/002/001.jpg)

![Game 002 Frame 002](games/002/002.jpg)

![Game 002 Frame 003](games/002/003.jpg)

![Game 002 Frame 004](games/002/004.jpg)

![Game 002 Frame 005](games/002/005.jpg)

![Game 002 Frame 006](games/002/006.jpg)

![Game 002 Frame 007](games/002/007.jpg)

![Game 002 Frame 008](games/002/008.jpg)

![Game 002 Frame 009](games/002/009.jpg)

![Game 002 Frame 010](games/002/010.jpg)

![Game 002 Frame 011](games/002/011.jpg)

![Game 002 Frame 012](games/002/012.jpg)

![Game 002 Frame 013](games/002/013.jpg)

![Game 002 Frame 014](games/002/014.jpg)

![Game 002 Frame 015](games/002/015.jpg)

![Game 002 Frame 016](games/002/016.jpg)

![Game 002 Frame 017](games/002/017.jpg)

![Game 002 Frame 018](games/002/018.jpg)

![Game 002 Frame 019](games/002/019.jpg)

![Game 002 Frame 020](games/002/020.jpg)

![Game 002 Frame 021](games/002/021.jpg)

![Game 002 Frame 022](games/002/022.jpg)

![Game 002 Frame 023](games/002/023.jpg)

![Game 002 Frame 024](games/002/024.jpg)

![Game 002 Frame 025](games/002/025.jpg)

![Game 002 Frame 026](games/002/026.jpg)

![Game 002 Frame 027](games/002/027.jpg)

![Game 002 Frame 028](games/002/028.jpg)

![Game 002 Frame 029](games/002/029.jpg)

![Game 002 Frame 030](games/002/030.jpg)

![Game 002 Frame 031](games/002/031.jpg)

![Game 002 Frame 032](games/002/032.jpg)

![Game 002 Frame 033](games/002/033.jpg)

![Game 002 Frame 034](games/002/034.jpg)

![Game 002 Frame 035](games/002/035.jpg)

![Game 002 Frame 036](games/002/036.jpg)

![Game 002 Frame 037](games/002/037.jpg)

![Game 002 Frame 038](games/002/038.jpg)

![Game 002 Frame 039](games/002/039.jpg)

![Game 002 Frame 040](games/002/040.jpg)

![Game 002 Frame 041](games/002/041.jpg)

![Game 002 Frame 042](games/002/042.jpg)

![Game 002 Frame 043](games/002/043.jpg)

![Game 002 Frame 044](games/002/044.jpg)

![Game 002 Frame 045](games/002/045.jpg)

![Game 002 Frame 046](games/002/046.jpg)

![Game 002 Frame 047](games/002/047.jpg)

![Game 002 Frame 048](games/002/048.jpg)

![Game 002 Frame 049](games/002/049.jpg)

![Game 002 Frame 050](games/002/050.jpg)

![Game 002 Frame 051](games/002/051.jpg)

![Game 002 Frame 052](games/002/052.jpg)

![Game 002 Frame 053](games/002/053.jpg)

![Game 002 Frame 054](games/002/054.jpg)

![Game 002 Frame 055](games/002/055.jpg)

![Game 002 Frame 056](games/002/056.jpg)

![Game 002 Frame 057](games/002/057.jpg)

![Game 002 Frame 058](games/002/058.jpg)

![Game 002 Frame 059](games/002/059.jpg)

![Game 002 Frame 060](games/002/060.jpg)

![Game 002 Frame 061](games/002/061.jpg)

### Test 3

![Game 003 Frame 001](games/003/001.jpg)

![Game 003 Frame 002](games/003/002.jpg)

![Game 003 Frame 003](games/003/003.jpg)

![Game 003 Frame 004](games/003/004.jpg)

![Game 003 Frame 005](games/003/005.jpg)

![Game 003 Frame 006](games/003/006.jpg)

![Game 003 Frame 007](games/003/007.jpg)

![Game 003 Frame 008](games/003/008.jpg)

![Game 003 Frame 009](games/003/009.jpg)

![Game 003 Frame 010](games/003/010.jpg)

![Game 003 Frame 011](games/003/011.jpg)

![Game 003 Frame 012](games/003/012.jpg)

![Game 003 Frame 013](games/003/013.jpg)

![Game 003 Frame 014](games/003/014.jpg)

![Game 003 Frame 015](games/003/015.jpg)

![Game 003 Frame 016](games/003/016.jpg)

![Game 003 Frame 017](games/003/017.jpg)

![Game 003 Frame 018](games/003/018.jpg)

![Game 003 Frame 019](games/003/019.jpg)

![Game 003 Frame 020](games/003/020.jpg)

![Game 003 Frame 021](games/003/021.jpg)

![Game 003 Frame 022](games/003/022.jpg)

![Game 003 Frame 023](games/003/023.jpg)

![Game 003 Frame 024](games/003/024.jpg)

![Game 003 Frame 025](games/003/025.jpg)

![Game 003 Frame 026](games/003/026.jpg)

![Game 003 Frame 027](games/003/027.jpg)

![Game 003 Frame 028](games/003/028.jpg)

![Game 003 Frame 029](games/003/029.jpg)

![Game 003 Frame 030](games/003/030.jpg)

![Game 003 Frame 031](games/003/031.jpg)

![Game 003 Frame 032](games/003/032.jpg)

![Game 003 Frame 033](games/003/033.jpg)

![Game 003 Frame 034](games/003/034.jpg)

![Game 003 Frame 035](games/003/035.jpg)

![Game 003 Frame 036](games/003/036.jpg)

![Game 003 Frame 037](games/003/037.jpg)

![Game 003 Frame 038](games/003/038.jpg)

![Game 003 Frame 039](games/003/039.jpg)

![Game 003 Frame 040](games/003/040.jpg)

![Game 003 Frame 041](games/003/041.jpg)

![Game 003 Frame 042](games/003/042.jpg)

![Game 003 Frame 043](games/003/043.jpg)

![Game 003 Frame 044](games/003/044.jpg)

![Game 003 Frame 045](games/003/045.jpg)

![Game 003 Frame 046](games/003/046.jpg)

![Game 003 Frame 047](games/003/047.jpg)

![Game 003 Frame 048](games/003/048.jpg)

![Game 003 Frame 049](games/003/049.jpg)

![Game 003 Frame 050](games/003/050.jpg)

![Game 003 Frame 051](games/003/051.jpg)

![Game 003 Frame 052](games/003/052.jpg)

![Game 003 Frame 053](games/003/053.jpg)

![Game 003 Frame 054](games/003/054.jpg)

![Game 003 Frame 055](games/003/055.jpg)

![Game 003 Frame 056](games/003/056.jpg)

![Game 003 Frame 057](games/003/057.jpg)

![Game 003 Frame 058](games/003/058.jpg)

![Game 003 Frame 059](games/003/059.jpg)

![Game 003 Frame 060](games/003/060.jpg)

![Game 003 Frame 061](games/003/061.jpg)

<!-- GAMES_IMAGES_END -->
