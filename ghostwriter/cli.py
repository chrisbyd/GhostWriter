# ghostwriter/cli.py

import click
from .repo_manager import ensure_repo
from .agent_wrapper import build_agent
from .indexer import build_index
from langchain.tools import tool, ToolRuntime



print("⟶ ghostwriter.cli module imported")

@click.group()
def cli():
    print("⟶ cli function defined")
    pass

@cli.command()
@click.argument("repo_url_or_path")
def index(repo_url_or_path):
    """Clone / use local path and build index."""
    repo_path = ensure_repo(repo_url_or_path)
    build_index(repo_path)
    click.echo(f"✅ Index built at {repo_path}")



@cli.command()
@click.argument("repo_url_or_path")
def chat(repo_url_or_path):
    """与仓库对话."""
    repo_path = ensure_repo(repo_url_or_path)
    # 你可能要先确保 index 已经构建
    agent = build_agent(repo_path)
    click.echo("🧠 Entering chat. Type your question or 'exit'.")
    while True:
        q = click.prompt("🗨️ You")
        if q.lower() in ("exit", "quit"):
            break
        resp = agent.invoke(
            {
                "messages": [
                    {"role": "user", "content": q}
                ]
            },
           context = repo_path
        )


        # 解析响应
        messages = resp.get("messages", [])
        if not messages:
            click.echo("⚠️ 没有收到任何回复。")
            continue

        # 获取最后一条 AI 消息
        ai_msg = None
        for m in reversed(messages):
            if isinstance(m, type(messages[-1])) and hasattr(m, "tool_calls") and m.tool_calls is not None:
                ai_msg = m
                break
            # 或者根据 role 属性判断
            if getattr(m, "role", None) in ("assistant", "ai"):
                ai_msg = m
                break

        if ai_msg is None:
            click.echo("⚠️ 没有找到 AI 的回复消息。")
            continue

      #  click.echo(f"\n📣 {persona} 回应：")

        tool_calls = getattr(ai_msg, "tool_calls", [])
        if tool_calls:
            click.echo("🔧 工具调用记录：")
            for tc in tool_calls:
                name = tc.get("name")
                args = tc.get("args")
                click.echo(f" • 工具名：{name}")
                click.echo(f"   参数：{args}")
            click.echo("\n🔍 检索／操作结果如下：")

        content = getattr(ai_msg, "content", "").strip()
        if content:
            click.echo(f"\n📜 最终回答：\n{content}\n")
        else:
            click.echo("⚠️ 最终回答为空。")

        click.echo("------\n")

@cli.command()
@click.argument("repo_url_or_path")
@click.argument("instruction")
def patch(repo_url_or_path, instruction):
    """基于 instruction 生成补丁."""
    repo_path = ensure_repo(repo_url_or_path)
    agent = build_agent(repo_path)
    resp = agent.run({"input": instruction, "repo_path": repo_path})
    click.echo(resp)

if __name__ == "__main__":
    cli()
