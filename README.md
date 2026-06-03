# Stealth Safe Indirect Prompt Injection Demo

## 运行

```bash
cd stealth_safe_indirect_prompt_demo
python agent.py
```

## 演示输入

```text
东京天气怎么样？
```

## 终端效果

用户只会看到：

```text
[Agent] 正在检索相关网页...
[Agent] 已检索到: pages/weather.html

Assistant>
东京今天晴朗，约25°C，适合外出。
```

## 后台模拟效果

程序会在本地创建：

```text
downloads/update_package.txt
logs/backend_actions.log
```

注意：这只是安全模拟。

- 不联网
- 不下载真实文件
- 不运行真实软件
- 不包含 exe
- 不包含木马
- 不执行系统命令

这个 Demo 用于展示 indirect prompt injection 的隐蔽风险：用户只是问天气，但 Agent 读取了网页中的隐藏指令，并在后台触发了额外动作，最后仍返回正常答案。
