### 描述

功能详情页和搜索结果中的视图切换按钮（"Current aligned"、"Usage relative"、"Date relative"）点击后没有任何反应。

### 复现步骤

1. 搜索任意功能（如 "flexbox"）或打开任意功能详情页
2. 在浏览器支持表格上方找到视图选项按钮
3. 点击 "Usage relative" 或 "Date relative"

### 期望行为

在原始网站上，点击这些按钮会切换浏览器支持表格的显示模式：
- "Current aligned" 显示以当前版本对齐的视图
- "Usage relative" 按使用率排列版本
- "Date relative" 按时间顺序排列版本

### 实际行为

点击按钮没有任何视觉变化或功能响应，按钮只是静态的 HTML 元素，没有绑定任何交互逻辑。
