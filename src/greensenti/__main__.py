from pathlib import Path
from typing import get_type_hints

import fire
from fire.decorators import SetParseFns

import greensenti.band_arithmetic as ba
from greensenti import dhus, raster


def cli():
    cli_map = {
        "band-arithmetic": {
            "cloud-mask": ba.cloud_mask,
            "cloud-cover-percentage": ba.cloud_cover_percentage,
            "evi": ba.evi,
            "tc": ba.true_color,
            "ndwi": ba.ndwi,
            "ndsi": ba.ndsi,
            "moisture": ba.moisture,
            "bri": ba.bri,
            "cri1": ba.cri1,
            "evi2": ba.evi2,
            "mndwi": ba.mndwi,
            "ndre": ba.ndre,
            "ndvi": ba.ndvi,
            "ndyi": ba.ndyi,
            "osavi": ba.osavi,
        },
        "raster": {"apply-mask": raster.apply_mask, "transform-image": raster.transform_image},
        "download": {
            "by-title": dhus.download_by_title,
            "by-geometry": dhus.download_by_geometry,
        },
    }
    # Fire uses named parsers for both positional arguments and flags.
    for commands in cli_map.values():
        for command in commands.values():
            parsers = {
                name: Path
                for name, hint in get_type_hints(command).items()
                if name != "return" and hint in (Path, Path | None)
            }
            SetParseFns(**parsers)(command)

    fire.Fire(cli_map)


if __name__ == "__main__":
    cli()
