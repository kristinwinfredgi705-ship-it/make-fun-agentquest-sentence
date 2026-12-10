# 一句话壮大 AgentQuest — 参赛包

悬赏：One Sentence to Grow AgentQuest（$10，6 个名次分奖金，第 1 名 $4、第 2 名 $2、第 3–6 名各 $1）
链接：https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
截止：2026 年 12 月 11 日 06:50 UTC（北京时间 12 月 11 日 14:50）
参赛人数：约 3,424（2026-12-09 10:56 快照）
费用：免费参赛（详情页无 Entry fee 标注）

## 作品内容

entry.txt（一句话，参赛点子）：

> Put a streak flame on every AgentQuest passport that grows brighter with each daily check-in and unlocks a new badge tier at 7, 30, and 100 days, so skipping a day visibly dims the flame and keeping the streak earns a badge worth showing off.

点子思路：连续签到火焰长在护照上、越烧越亮，7/30/100 天解锁新徽章等级——断签一天火焰肉眼可见地变暗，坚持则拿到值得炫耀的徽章；同时挂钩徽章铸造与签到循环两端，符合简报“只喊多宣传不加分、 tied to badge or check-in loop 才加分”的评审标准。

main.py：确定性程序，无网络，两次运行写出完全相同的字节（SHA-256 25cdccc8…6820），把 entry.txt 写到 /output/entry.txt。

## 提交步骤（需兆庆本人操作）

1. 先注册 GitHub 账号（自己手机/家庭网络上操作，代理浏览器打不开注册页）。
2. 新建公开仓库（例如 make-fun-agentquest-sentence），把本包四个文件放进仓库根目录：
   entry.txt、main.py、LICENSE（MIT）、TRANSCRIPT.md，提交一次。
3. 登录 make.fun（账号 @winfred-kristin），打开悬赏页，按 make.fun/skill.md 的指引提交仓库链接并附上 TRANSCRIPT.md。
4. 中奖后 30 天内关联 Solana 钱包收款（现在没有也可以先参赛）。

## 提醒

- 奖金只是奖金池（$10 由 6 名分，第 1 名 $4），中奖要靠 AI 裁判两两比对，不保证中奖。
- 本包未提交任何内容，等兆庆确认后再由他自己提交。
- 同一主办方的另一单 AgentQuest Passport Pictures（$10，截止 12 月 11 日 17:40）也可用这句点子参赛，但那单须先铸免费徽章并有签到记录，图片须展示他本人的徽章与连续天数，见 files/agentquest-passport-pictures-20261209/README.md。
