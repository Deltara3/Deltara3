from typing import Optional, Callable, Any
from rich.console import Console
from rich._export_format import CONSOLE_SVG_FORMAT
from theme import THEME

type Function = Callable[..., Any]
type Output = Optional[str]

console = Console(record = True, width = 42)

COMMANDS = []
LANGUAGES = ["Rust", "Swift", "Python", "SPWN"]
PROJECTS = ["Subayai", "CHP", "Deject"]

SVG_FORMAT = CONSOLE_SVG_FORMAT.replace(
    "line-height: {line_height}px;",
    (
        "line-height: {line_height}px;\n"
        "        font-variant-ligatures: none;\n"
        '        font-feature-settings: "liga" 0, "calt" 0;'
    )
)

def command(func: Optional[Function] = None, *, args: Optional[list[str]] = None) -> Any:
    def decorator(func: Function) -> Function:
        COMMANDS.append((func, args))
        return func

    if callable(func):
        return decorator(func)

    return decorator

@command
def whoami() -> Output:
    return "Deltara"

@command(args = ["about.txt"])
def cat() -> Output:
    return (
        "Hobbyist software developer\n\n"
        "Languages:"
        "\n- " + "\n- ".join(LANGUAGES)
    )

@command(args = ["-a", "projects"])
def ls() -> Output:
    dirs = ["[bright_blue].[/]", "[bright_blue]..[/]"]

    for project in PROJECTS:
        dirs.append(f"[bright_blue]{project}[/]")

    return '\n'.join(dirs)

@command
def logout() -> Output:
    return None

if __name__ == "__main__":
    prompt = (
        "[bright_black][[/][red]deltara3[/]@[bright_blue]github[/] "
        "[yellow]~[/][bright_black]][/]"
    )

    for (command, args) in COMMANDS:
        cmdline = [f"[green]{command.__name__}[/]"]
        output = command()

        if args is not None:
            for arg in args:
                if arg.startswith("--") or arg.startswith("-"):
                    cmdline.append(f"[yellow]{arg}[/]")
                else:
                    cmdline.append(arg)

        if output is not None:
            console.print(f"{prompt} {' '.join(cmdline)}\n{output}\n")
        else:
            console.print(f"{prompt} {' '.join(cmdline)}\n")

    console.save_svg(
        "profile.svg",
        title = "",
        theme = THEME,
        code_format=SVG_FORMAT
    )
