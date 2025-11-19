import typer

def main(name: str,count : int = 1):
    """
    名前を指定された回数を表示するシンプルはCLI
    """
    for _ in range(count):
        typer.echo(f"こんにちは、{name}さん！")

if __name__ == "__main__":
    typer.run(main)
