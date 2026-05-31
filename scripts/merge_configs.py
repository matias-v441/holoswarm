#!/usr/bin/env python3

from pathlib import Path
import argparse
import shutil

from omegaconf import OmegaConf


def existing_dir(path: str) -> Path:
    directory = Path(path)
    if not directory.is_dir():
        raise argparse.ArgumentTypeError(f"directory does not exist: {directory}")
    return directory


def load_config(path: Path):
    config = OmegaConf.load(path)
    return config if config is not None else OmegaConf.create({})


def is_regular_source_file(path: Path) -> bool:
    return path.is_file() and not path.name.endswith(".override.yaml")


def main():
    parser = argparse.ArgumentParser(
        description="Generate merged setup configs into a sibling _config directory."
    )
    parser.add_argument("base_dir", type=existing_dir)
    parser.add_argument("override_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
        
    args = parser.parse_args()

    output_dir = args.outpur_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    base_files = {path.name: path for path in args.base_dir.iterdir() if is_regular_source_file(path)}

    target_files, override_files = {},{}
    if args.override_dir.is_dir():
        target_files = {path.name: path for path in args.override_dir.iterdir() if is_regular_source_file(path)}
        override_files = {
            f"{path.name.removesuffix('.override.yaml')}.yaml": path
            for path in args.override_dir.iterdir()
            if path.is_file() and path.name.endswith(".override.yaml")
        }

    config_files = sorted(base_files.keys() | target_files.keys() | override_files.keys())
    for filename in config_files:
        output_file = output_dir / filename

        if filename in override_files:
            if filename not in base_files:
                raise FileNotFoundError(
                    f"cannot apply {override_files[filename]}: missing {args.base_dir / filename}"
                )

            cfg = OmegaConf.merge(load_config(base_files[filename]), load_config(override_files[filename]))
            OmegaConf.save(config=cfg, f=output_file)
        elif filename in target_files:
            shutil.copyfile(target_files[filename], output_file)
        else:
            shutil.copyfile(base_files[filename], output_file)


if __name__ == "__main__":
    main()
