from pathlib import Path

import numpy as np
import slint
from PIL import Image, ImageEnhance, ImageFile


class ImageMixin:
    def __init__(self):
        super().__init__()

    def deal_image_slint(
        self,
        path: str,
        scale: int,
        rotation: int,
        brightness: int,
        contrast: int,
        saturation: int,
        crop_x: int = 0,
        crop_y: int = 0,
        crop_width: int = 100,
        crop_height: int = 100,
    ) -> slint.Image:
        original_image = Image.open(path)
        edited_image = self._deal_image(
            original_image, scale, rotation, brightness, contrast, saturation, crop_x, crop_y, crop_width, crop_height
        )
        array = np.array(edited_image)
        slint_image = slint.Image.load_from_array(array)
        return slint_image

    def deal_and_save_image_slint(
        self,
        path: str,
        scale: int,
        rotation: int,
        brightness: int,
        contrast: int,
        saturation: int,
        crop_x: int,
        crop_y: int,
        crop_width: int,
        crop_height: int,
        save_path: str,
    ) -> None:
        original_image = Image.open(path)
        edited_image = self._deal_image(
            original_image, scale, rotation, brightness, contrast, saturation, crop_x, crop_y, crop_width, crop_height
        )
        format = self.file_format(save_path)
        edited_image.save(save_path, format=format)

    def file_format(self, save_path: str) -> str:
        suffix = Path(save_path).suffix.lower()
        if suffix.startswith("."):
            suffix = suffix[1:]
        return suffix or "png"

    def _deal_image(
        self,
        original_image: ImageFile.ImageFile,
        scale: int,
        rotation: int,
        brightness: int,
        contrast: int,
        saturation: int,
        crop_x: int,
        crop_y: int,
        crop_width: int,
        crop_height: int,
    ) -> Image:
        # Open the image with Pillow
        edited_image = original_image.copy()

        # Apply rotation
        if rotation != 0:
            edited_image = edited_image.rotate(rotation, expand=True)

        # Apply scale
        if scale != 100:
            width, height = edited_image.size
            new_width = int(width * scale / 100)
            new_height = int(height * scale / 100)
            edited_image = edited_image.resize((new_width, new_height), Image.Resampling.LANCZOS)

        # Apply brightness
        if brightness != 100:
            enhancer = ImageEnhance.Brightness(edited_image)
            edited_image = enhancer.enhance(brightness / 100)

        # Apply contrast
        if contrast != 100:
            enhancer = ImageEnhance.Contrast(edited_image)
            edited_image = enhancer.enhance(contrast / 100)

        # Apply saturation
        if saturation != 100:
            enhancer = ImageEnhance.Color(edited_image)
            edited_image = enhancer.enhance(saturation / 100)

        # Apply crop if crop parameters are provided
        if crop_width < 100 or crop_height < 100 or crop_x > 0 or crop_y > 0:
            width, height = edited_image.size
            left = int(width * crop_x / 100)
            top = int(height * crop_y / 100)
            right = int(width * (crop_x + crop_width) / 100)
            bottom = int(height * (crop_y + crop_height) / 100)

            # Ensure coordinates are within image bounds
            left = max(0, min(left, width))
            top = max(0, min(top, height))
            right = max(left, min(right, width))
            bottom = max(top, min(bottom, height))

            edited_image = edited_image.crop((left, top, right, bottom))

        return edited_image
