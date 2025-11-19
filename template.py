import typer
import enum
from pathlib import Path

class Framework(str, enum.Enum):
    fastapi = "fastapi"
    django = "django"

def create_fastapi_template(project_path: Path):
    """FastAPIの最小構成ファイルを作成します"""

    #フォルダがなければ作成
    project_path.mkdir(parents = True, exist_ok = True)
    
    main_py_content = """from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "FastAPI"}
"""

    #requirements.txt の中身
    requirements_content = "fastapi\nuvicorn[standard]\n"

    #ファイルを書き込む
    (project_path / "main.py").write_text(main_py_content)
    (project_path / "requirements.txt").write_text(requirements_content)
    typer.secho(f"  ✓ {project_path / 'main.py'} を作成しました", fg=typer.colors.GREEN)
    typer.secho(f"  ✓ {project_path / 'requirements.txt'} を作成しました", fg=typer.colors.GREEN)

def create_django_template(project_path: Path):
    """Djangoの最小構成ファイルを作成します"""

    project_path.mkdir(parents=True, exist_ok=True)

    #requirements.txtの中身
    requirements_content = "django\n"
    (project_path / "requirements.txt").write_text(requirements_content)

    (project_path / "README.md").write_text(f"# {project_path.name} (Django Project)\n")
    
    typer.secho(f"  ✓ {project_path / 'requirements.txt'} を作成しました", fg=typer.colors.GREEN)
    typer.secho(f"  ✓ {project_path / 'README.md'} を作成しました", fg=typer.colors.GREEN)

def main(
        framework: Framework = typer.Argument(..., help="作成するプロジェクトのフレームワーク(fastapi or django)"),
        project_name: str = typer.Argument(..., help="新しいプロジェクトの名前(例: my_api)")
):
    """
    FastAPIまたはDjangoのプロジェクトテンプレートを作成します
    """
    
    typer.secho(f"✨ {framework.value}のプロジェクト '{project_name}' を作成します...",fg=typer.colors.BRIGHT_BLUE)
    project_path = Path(project_name)
    
    #選択に応じて、呼び出す関数を切り替える
    if framework == Framework.fastapi:
        create_fastapi_template(project_path)
    elif framework == Framework.django:
        create_django_template(project_path)
    
    typer.secho(f"🎉 プロジェクトの作成が完了しました！", fg=typer.colors.BRIGHT_GREEN)
    typer.secho(f"cd {project_name}")
    typer.secho(f"pip install -r requirements.txt")
    if framework == Framework.fastapi:
        typer.secho(f"uvicorn main:app --reload")

if __name__ == "__main__":
    typer.run(main)