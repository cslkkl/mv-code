# mv-code 架构说明

## 是什么

给 AI 编码 agent 用的 skill：输入一个歌名，产出由代码绘制的 MV（mp4）。零 AI 生图，可无损重渲。

## 目录

- `SKILL.md` — skill 的唯一主入口（步骤、契约、验收）
- `references/` — 分步文档：`00-setup.md` → `01-song.md` → `02-art.md` → `03-character.md` → `04-storyboard.md` → `05-transition.md` → `06-keyframes.md` → `07-build.md` → `08-review.md`；另有 `playbook.md`、`hyperframes.md`、`musicdl.md`
- `agents/openai.yaml` — agent 配置
- `docs/verification.md` — 验证记录；`docs/*.png` — 示例帧
