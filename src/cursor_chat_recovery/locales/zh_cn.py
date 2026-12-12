"""Simplified Chinese catalog.

Keys are the English source strings as they appear in the code, so a string
that was never translated here simply stays English.
"""
from __future__ import annotations

from cursor_chat_recovery.locales.en import HELP_TEXT

ZH_HELP_TEXT = """\
全局
  ?            打开本帮助
  q            退出
  esc          返回 / 取消（会先清除正在输入的筛选词）
  ctrl-c       强制退出

工作区（项目列表）
  up/down      移动选择          pgup/pgdn    翻页
  enter        打开该工作区的会话
  s            切换排序（最近活跃 / 会话数 / 名称 / 状态）
  /            按名称或路径筛选（enter 保留，esc 清除）

会话（工作区内）
  up/down      移动选择          pgup/pgdn    翻页
  enter        查看消息
  space        选中 / 取消选中会话，用于批量操作
  m            把选中的（或高亮的）会话移动到其他工作区
  e            把选中的（或高亮的）会话导出为桌面上的 markdown 文件
  e            导出该会话

移动会话前会先写入带时间戳的备份；此时 Cursor 必须处于关闭状态。
"""

MESSAGES: dict[str, str] = {
    # 标题
    "Workspaces": "工作区",
    "Move to": "移动到",
    "Confirm": "确认",
    "Result": "结果",
    "Help": "帮助",
    "Schema mismatch": "数据库结构不匹配",
    # 底部快捷键提示
    "[?] help  [q] quit": "[?] 帮助  [q] 退出",
    "[enter] open  [s] sort  [/] filter  [↑/↓] move":
        "[enter] 打开  [s] 排序  [/] 筛选  [↑/↓] 移动",
    "type to filter  [enter] done  [esc] clear": "输入以筛选  [enter] 完成  [esc] 清除",
    "[enter] open  [space] select  [a] all  [A] none  [m] move  [e] export  [esc] back":
        "[enter] 打开  [space] 选择  [a] 全选  [A] 取消选择  [m] 移动  [e] 导出到桌面  [esc] 返回",
    "[e] export  [↑/↓ pgup/pgdn] scroll  [r] tool results  [esc] back":
        "[e] 导出到桌面  [↑/↓ pgup/pgdn] 滚动  [r] 工具结果  [esc] 返回",
    "[enter] choose  [/] filter  [esc] cancel": "[enter] 选择  [/] 筛选  [esc] 取消",
    "[y] yes  [n]/[esc] no": "[y] 是  [n]/[esc] 否",
    "[y] yes  [n]/[Esc] no": "[y] 是  [n]/[Esc] 否",
    "[esc] close": "[esc] 关闭",
    "[Esc] close": "[Esc] 关闭",
    "[q] quit": "[q] 退出",
    # 状态与空态
    " [READ-ONLY]": " [只读]",
    "Loading…": "加载中…",
    "Error: {error}": "错误：{error}",
    "(no workspaces)": "（没有工作区）",
    "(no chats)": "（没有会话）",
    "(no messages)": "（没有消息）",
    "(unnamed)": "（未命名）",
    "(no matching workspaces)": "（没有匹配的工作区）",
    "{n} selected": "已选 {n} 项",
    "sorted by: {key}": "排序方式：{key}",
    "{shown}/{total} shown": "显示 {shown}/{total}",
    "filter: {text}": "筛选：{text}",
    # 表头
    "HEALTH": "状态",
    "CHATS": "会话数",
    "LAST ACTIVITY": "最近活跃",
    "NAME": "名称",
    "DATE": "日期",
    "MSGS": "消息数",
    "PATH": "路径",
    # 排序项
    "last_activity": "最近活跃",
    "chat_count": "会话数",
    "name": "名称",
    "health": "状态",
    # 工作区健康状态
    "ok": "正常",
    "obsolete": "已废弃",
    "config-missing": "缺少配置",
    "orphan": "孤立",
    "empty-storage": "存储为空",
    # 消息角色
    "USER": "用户",
    "ASSISTANT": "助手",
    "SYSTEM": "系统",
    "TOOL": "工具",
    "UNKNOWN": "未知",
    # 导出内容
    "Thinking summary": "思考摘要",
    "Tool call: {name}": "工具调用：{name}",
    "Parameters:": "参数：",
    "Result:": "结果：",
    "Keep timestamps in the export?": "导出时保留时间戳？",
    "Export the context the agent received?": "导出 agent 实际收到的上下文？",
    # 弹窗与结果
    "Exported {n} file(s) to {dir}": "已导出 {n} 个文件到 {dir}",
    "Total: {size}, about {tokens} tokens":
        "共 {size}，约 {tokens} tokens（与 Cursor 给 agent 的上下文同量级）",
    "Read-only mode: mutations disabled.": "只读模式：修改操作已禁用。",
    "Move failed: {error}": "移动失败：{error}",
    "Moved {n} chat(s) to {name}.": "已将 {n} 个会话移动到 {name}。",
    "Backup: {path}": "备份：{path}",
    'Move {n} chat(s) to "{name}" ({path})?\nA backup will be written.':
        '将 {n} 个会话移动到“{name}”（{path}）？\n将先写入一份备份。',
    "Move {n} chat(s){src} to:": "将 {n} 个会话{src}移动到：",
    'from "{name}"': "从“{name}”",
    " (current)": "（当前）",
    HELP_TEXT: ZH_HELP_TEXT,
}
