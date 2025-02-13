import shutil
from pathlib import Path

import click
from loguru import logger

data_path = Path("data").resolve()
raw = data_path / "raw"
DEFAULT_OUTPUT_FOLDER = data_path / "20news"
VERSIONS = {
    "original": raw / "20news-19997.tar.gz",
    "bydate": raw / "20news-bydate.tar.gz",
    "filtered": raw / "20news-18828.tar.gz",
}


@click.command()
@click.argument("src", type=click.Path(exists=True, file_okay=True, dir_okay=False, readable=True))
@click.argument(
    "dest",
    type=click.Path(file_okay=False, dir_okay=True, writable=True),
    default=data_path / "20news",
)
@click.option(
    "-y", "--yes", "yes", is_flag=True, help="Skips all confirmation prompts.", default=False
)
def main(src: Path, dest: Path = DEFAULT_OUTPUT_FOLDER, *, yes: bool = False) -> None:
    """Função principal para descompactar arquivos de dados.
    Descompacta o arquivo correspondente à versão fornecida e o extrai para o diretório "20news".

    Observe que o diretório "20news" será sobrescrito se existir ou criado se não existir.

    SRC: Caminho para o arquivo compactado (.tar.gz).

    DEST: Diretório para extrair os arquivos. [Default: "data/20news"]
    """
    filename = Path(src)
    dest = Path(dest)
    # filename = VERSIONS[version]

    if not filename.exists():
        logger.error(
            f"File {filename} not found. Maybe you need to download it first (with `dvc pull`)?"
        )
        raise click.Abort()

    if filename.suffix == ".dvc":
        msg = "\n".join(
            [
                f"File {filename} is a DVC file.",
                "Use one of the following commands to download the actual data:\n",
                f"    $  dvc update {filename}",
                f"    $  dvc pull {filename}",
            ]
        )
        logger.error(msg)
        raise click.Abort()

    if not str(filename.resolve()).endswith(".tar.gz"):
        logger.error(
            f"Invalid file {filename} with extension '{filename.suffix}'. Must be a .tar.gz file."
        )
        raise click.Abort()

    if not dest.exists():
        logger.info(f"Creating output directory {dest}")
        dest.mkdir(parents=True, exist_ok=True)
    elif not dest.is_dir():
        logger.error(f"Destination {dest} is not a directory")
        raise click.Abort()
    else:
        logger.debug(f"Using existing output directory {dest}")

    logger.info("Preparing to unpack {} to {}.", filename, dest)

    if not yes:
        click.confirm(f"I will unpack {filename} to {dest}. Proceed?", abort=True)

    shutil.unpack_archive(filename, dest, format="gztar")
    logger.info(f"Unpacked {filename} to {dest}")


if __name__ == "__main__":
    main()
