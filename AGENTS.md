# mv-code — 维护索引

「歌名 → 代码 MV」的 AI skill（技能包），不是 GUI 工具。
入口 [SKILL.md](SKILL.md) · 对外门面 [README.md](README.md)。

## 全局规则

- 流程与硬约束以 [SKILL.md](SKILL.md) 为准；分步参考在 `references/00-setup.md` … `08-review.md`，主线见 `references/playbook.md`。
- 零 AI 生图：画面全部由代码绘制（Canvas 2D / p5.brush / DOM+CSS），经 HyperFrames 渲染。
- 产物与验证记录见 [docs/verification.md](docs/verification.md)；`agents/openai.yaml` 是 agent 配置。
- 设计说明 → [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)。

## 待办

- [ ] 自动化检查（链接校验 / 换行校验）与 CI 尚未接入。
