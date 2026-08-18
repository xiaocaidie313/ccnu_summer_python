import sys
import time
import random

# Ensure UTF-8 output encoding on Windows console
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn, TimeRemainingColumn
from rich.syntax import Syntax
from rich.tree import Tree
from rich import print as rprint

console = Console()

def show_banner():
    banner_text = """
 [bold cyan]======================================================[/bold cyan]
 [bold yellow]   🚀 CCNU Summer Python - AI Share Terminal Demo  [/bold yellow]
 [bold cyan]======================================================[/bold cyan]
 [dim]华中师范大学 Python 暑期课程 - AI 人工智能终端互动演示[/dim]
    """
    console.print(Panel(banner_text, style="bold blue", expand=False))

def simulate_training():
    console.print("\n[bold magenta]1. 🏋️ 模拟人工智能模型训练过程 (AI Model Training)...[/bold magenta]")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        TimeRemainingColumn(),
        console=console
    ) as progress:
        task = progress.add_task("[green]Training Transformer Model...", total=100)
        
        loss = 2.45
        acc = 35.0
        
        for epoch in range(1, 101):
            time.sleep(0.02)
            loss *= 0.965 + random.uniform(-0.01, 0.01)
            acc += (100.0 - acc) * 0.04 + random.uniform(-0.2, 0.2)
            acc = min(acc, 98.6)
            
            progress.update(
                task, 
                advance=1, 
                description=f"[green]Epoch {epoch:03d}/100 | Loss: {loss:.4f} | Acc: {acc:.2f}%"
            )
            
    console.print("[bold green]✓ 模型训练完成！最优先模型权重已保存至 ./checkpoint.pt[/bold green]\n")

def show_benchmark_table():
    console.print("[bold magenta]2. 📊 人工智能分类模型 Benchmark 评估结果比对[/bold magenta]")
    
    table = Table(title="CCNU AI Model Performance Leaderboard", header_style="bold cyan")
    table.add_column("模型名称 (Model)", style="bold yellow")
    table.add_column("准确率 (Accuracy)", justify="right", style="green")
    table.add_column("F1 分数", justify="right", style="magenta")
    table.add_column("推理延迟 (Latency)", justify="right", style="cyan")
    table.add_column("参数量 (Params)", justify="right", style="dim")
    
    table.add_row("Random Forest Classifier", "94.2%", "0.938", "1.2 ms", "0.5 M")
    table.add_row("Support Vector Machine (RBF)", "96.5%", "0.961", "3.8 ms", "N/A")
    table.add_row("Lightweight CNN", "97.8%", "0.975", "5.1 ms", "2.1 M")
    table.add_row("CCNU Transformer-Base", "99.1%", "0.990", "12.4 ms", "110 M")
    
    console.print(table)
    console.print()

def show_architecture_tree():
    console.print("[bold magenta]3. 🧠 AI 管道技术拓扑结构 (System Pipeline Architecture)[/bold magenta]")
    
    tree = Tree("[bold yellow]CCNU AI Pipeline Project[/bold yellow]")
    
    data_node = tree.add("📁 Data Preprocessing Layer")
    data_node.add("📄 Tokenizer & Normalization")
    data_node.add("🧹 Cleaning & Augmentation")
    
    model_node = tree.add("🧠 Deep Learning Core Layer")
    model_node.add("⚡ Multi-Head Attention Mechanisms")
    model_node.add("📉 Cross-Entropy Loss & AdamW Optimizer")
    
    deploy_node = tree.add("🚀 Deployment & API Interface")
    deploy_node.add("🌐 Streamlit Interactive Web App (app.py)")
    deploy_node.add("🖥️ Terminal Interactive CLI (cli_demo.py)")
    
    console.print(tree)
    console.print()

def main():
    console.clear()
    show_banner()
    
    simulate_training()
    show_benchmark_table()
    show_architecture_tree()
    
    console.print(Panel("[bold yellow]🎉 恭喜！演示全部执行完毕。推荐运行 `streamlit run app.py` 开启 Web 交互模式！[/bold yellow]", style="green"))

if __name__ == "__main__":
    main()
