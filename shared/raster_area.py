from typing import Tuple

import numpy as np
from rasterio.crs import CRS
from rasterio.transform import Affine


EARTH_RADIUS_M = 6371007.2


def pixel_area_ha(
    transform: Affine,
    shape: Tuple[int, int],
    crs: CRS,
) -> np.ndarray:
    """Return the area of each pixel in hectares."""
    if crs is None:
        raise ValueError("Raster sem CRS definido.")

    if not crs.is_geographic:
        return np.full(
            shape,
            abs(transform.a * transform.e) / 10000,
            dtype=np.float64,
        )

    rows = np.arange(shape[0])
    top_lat = np.radians(transform.f + rows * transform.e)
    bottom_lat = np.radians(transform.f + (rows + 1) * transform.e)
    pixel_width = np.radians(abs(transform.a))
    row_area = (
        EARTH_RADIUS_M**2
        * pixel_width
        * np.abs(np.sin(top_lat) - np.sin(bottom_lat))
    )
    return np.repeat(row_area[:, None], shape[1], axis=1) / 10000
